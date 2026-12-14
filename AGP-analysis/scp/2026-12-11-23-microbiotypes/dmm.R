#!/usr/bin/env Rscript
# Microbiotypes of the AGP cohort: Dirichlet-multinomial mixtures on genus counts, with a PAM cross-check and
# bootstrap stability. Called by main.py:
#   Rscript dmm.R <genus_counts.tsv> <out_dir> <min_prevalence> <k_max> <n_boot> <threads> <seed>
# genus_counts.tsv: genera (rows) x samples (columns), integer counts, first column = lineage.
suppressPackageStartupMessages({
  library(DirichletMultinomial); library(cluster); library(fpc); library(vegan); library(parallel)
})

# adjusted Rand index (Hubert & Arabie 1985) without an extra dependency
adjustedRandIndex_safe <- function(a, b) {
  tab <- table(a, b); n <- sum(tab)
  sum_ij <- sum(choose(tab, 2)); sum_a <- sum(choose(rowSums(tab), 2)); sum_b <- sum(choose(colSums(tab), 2))
  expected <- sum_a * sum_b / choose(n, 2); maxi <- (sum_a + sum_b) / 2
  if (maxi == expected) return(1)
  (sum_ij - expected) / (maxi - expected)
}
args <- commandArgs(trailingOnly = TRUE)
if (length(args) != 7) stop("usage: dmm.R counts.tsv out_dir min_prevalence k_max n_boot threads seed")
counts_path <- args[1]; out <- args[2]; min_prev <- as.numeric(args[3]); k_max <- as.integer(args[4])
n_boot <- as.integer(args[5]); threads <- as.integer(args[6]); seed <- as.integer(args[7])
dir.create(out, showWarnings = FALSE, recursive = TRUE)
set.seed(seed)

# ---- 1. counts, prevalence filter, "other" pool (sample totals conserved) ----
X <- read.delim(counts_path, check.names = FALSE, row.names = 1)
X <- as.matrix(X); storage.mode(X) <- "numeric"
prev <- rowMeans(X > 0)
keep <- prev >= min_prev
other <- colSums(X[!keep, , drop = FALSE])
M <- rbind(X[keep, , drop = FALSE], other = other)
M <- t(M)                                       # samples x features, as DMM wants
storage.mode(M) <- "integer"
write.csv(data.frame(lineage = rownames(X), prevalence = prev, kept = keep), file.path(out, "feature_filter.csv"), row.names = FALSE)
cat(sprintf("features kept %d of %d (prevalence >= %.2f); other = %.2f%% of reads\n", sum(keep), length(keep), min_prev, 100 * sum(other) / sum(X)))

# ---- 2. DMM for K = 1..k_max ----
# every stage below is skipped when its output already exists, so an interrupted run (job 12477445 hit its 24 h limit
# in the cross-check stage) resumes from the saved fits instead of refitting
fits_path <- file.path(out, "dmm_fits_all_K.rds")
if (file.exists(fits_path)) {
  fits <- readRDS(fits_path); cat("reusing", fits_path, "\n")
} else {
  fits <- mclapply(seq_len(k_max), function(k) dmn(M, k, verbose = FALSE, seed = seed + k), mc.cores = min(threads, k_max))
  saveRDS(fits, fits_path)
}
fit_tab <- data.frame(K = seq_len(k_max), laplace = sapply(fits, laplace), bic = sapply(fits, BIC), aic = sapply(fits, AIC))
write.csv(fit_tab, file.path(out, "dmm_fit_statistics.csv"), row.names = FALSE)
k_best <- fit_tab$K[which.min(fit_tab$laplace)]
best <- fits[[k_best]]
saveRDS(best, file.path(out, "dmm_fit_bestK.rds"))

post <- mixture(best)                           # posterior membership probabilities
cl <- apply(post, 1, which.max)
pmax <- apply(post, 1, max)
assign <- data.frame(sample_name = rownames(M), microbiotype = paste0("MT", cl), posterior_max = pmax,
                     intermediate = pmax < 0.8, stringsAsFactors = FALSE)
for (k in seq_len(k_best)) assign[[paste0("p_MT", k)]] <- post[, k]
write.csv(assign, file.path(out, "sample_microbiotype.csv"), row.names = FALSE)

# per-cluster drivers: fitted Dirichlet parameters -> expected proportions; and observed mean proportions
alpha <- fitted(best)                           # features x K
expected <- sweep(alpha, 2, colSums(alpha), "/")
P <- M / rowSums(M)
observed <- sapply(seq_len(k_best), function(k) colMeans(P[cl == k, , drop = FALSE]))
drivers <- data.frame(feature = rownames(alpha), expected, observed, check.names = FALSE)
names(drivers) <- c("feature", paste0("expected_MT", seq_len(k_best)), paste0("observed_mean_MT", seq_len(k_best)))
# contribution of each feature to each component's difference from the overall mean (Holmes et al. 2012, Fig. style)
overall <- colMeans(P)
for (k in seq_len(k_best)) drivers[[paste0("log2fc_MT", k)]] <- log2((expected[, k] + 1e-6) / (overall + 1e-6))
write.csv(drivers, file.path(out, "microbiotype_drivers.csv"), row.names = FALSE)

# ---- 3. PAM cross-check on Bray-Curtis and Jensen-Shannon distance of proportions ----
# Jensen-Shannon distance between every pair of rows of the proportion matrix P (rows sum to 1):
# sqrt(H(mean) - mean(H)) with natural-log Shannon entropy; returns a 'dist' object of nrow(P) samples.
jsd <- function(P) {
  # Shannon entropy (nats) of each row of Q, with 0 * log(0) taken as 0; returns one value per row.
  Hrows <- function(Q) { L <- Q * log(Q); L[Q == 0] <- 0; -rowSums(L) }   # Shannon entropy of each row, vectorised
  n <- nrow(P); D <- matrix(0, n, n)
  hp <- Hrows(P)
  for (i in seq_len(n - 1)) {
    Mi <- sweep(P[(i + 1):n, , drop = FALSE], 2, P[i, ], "+") / 2   # sweep: a plain '+' would recycle P[i, ] down the columns
    hm <- Hrows(Mi)
    D[i, (i + 1):n] <- D[(i + 1):n, i] <- sqrt(pmax(hm - (hp[i] + hp[(i + 1):n]) / 2, 0))
  }
  as.dist(D)
}
pam_path <- file.path(out, "pam_cross_check.csv")
if (file.exists(pam_path)) {
  pam_tab <- read.csv(pam_path); cat("reusing", pam_path, "\n")
} else {
d_bc <- vegdist(P, method = "bray")
d_js <- jsd(P)
pam_tab <- do.call(rbind, lapply(2:k_max, function(k) {
  pb <- pam(d_bc, k, diss = TRUE); pj <- pam(d_js, k, diss = TRUE)
  data.frame(K = k,
             ch_bray = calinhara(cmdscale(d_bc, k = 10), pb$clustering),
             sil_bray = pb$silinfo$avg.width,
             ch_jsd = calinhara(cmdscale(d_js, k = 10), pj$clustering),
             sil_jsd = pj$silinfo$avg.width,
             ari_pam_bray_vs_dmm = if (k == k_best) adjustedRandIndex_safe(pb$clustering, cl) else NA,
             ari_pam_jsd_vs_dmm = if (k == k_best) adjustedRandIndex_safe(pj$clustering, cl) else NA)
}))
write.csv(pam_tab, pam_path, row.names = FALSE)
}

# prediction strength (Tibshirani & Walther 2005) of PAM on Jensen-Shannon, K = 2..min(k_max, 8), on a seeded subsample of
# PS_N samples: on all 9,127 samples (20 repeats x 7 K of PAM on a 9,127 x 9,127 matrix) it did not finish within 24 h
PS_N <- 2000
ps_path <- file.path(out, "prediction_strength_jsd.csv")
if (!file.exists(ps_path)) {
  set.seed(seed)
  sub <- sort(sample(nrow(P), min(PS_N, nrow(P))))
  d_js_sub <- jsd(P[sub, , drop = FALSE])
  ps <- tryCatch(prediction.strength(d_js_sub, Gmin = 2, Gmax = min(k_max, 8), M = 10, clustermethod = claraCBI, usepam = TRUE, diss = TRUE,
                                     classification = "averagedist", count = FALSE),
                 error = function(e) { message("prediction.strength failed: ", conditionMessage(e)); NULL })
  if (!is.null(ps)) write.csv(data.frame(K = 2:min(k_max, 8), prediction_strength = ps$mean.pred[2:min(k_max, 8)], n_samples = length(sub), repeats = 10), ps_path, row.names = FALSE)
}

# ---- 4. bootstrap stability of the DMM at k_best: refit on 80% subsamples, ARI vs the full fit ----
boot_path <- file.path(out, "bootstrap_ari.csv")
if (file.exists(boot_path)) { boot <- read.csv(boot_path)$ari; cat("reusing", boot_path, "\n") } else {
boot <- unlist(mclapply(seq_len(n_boot), function(b) {
  set.seed(seed + 1000 + b)
  idx <- sample(nrow(M), floor(0.8 * nrow(M)))
  f <- tryCatch(dmn(M[idx, ], k_best, verbose = FALSE, seed = seed + 1000 + b), error = function(e) NULL)
  if (is.null(f)) return(NA_real_)
  adjustedRandIndex_safe(apply(mixture(f), 1, which.max), cl[idx])
}, mc.cores = threads))
write.csv(data.frame(bootstrap = seq_len(n_boot), ari = boot), boot_path, row.names = FALSE)
}

cat(sprintf("K_best=%d sizes=%s intermediate=%d boot_ARI_median=%.3f\n", k_best, paste(table(cl), collapse = "/"),
            sum(assign$intermediate), median(boot, na.rm = TRUE)))

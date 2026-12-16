#!/usr/bin/env Rscript
# Enzyme microbiotypes: Dirichlet-multinomial mixtures on a per-sample EC count matrix (AGP-enzyme-analysis step 6).
# Adapted from AGP-analysis/scp/2026-12-11-23-microbiotypes/dmm.R (same dmn() call, same seed scheme seed + K, mclapply over K);
# differences: no prevalence filter / 'other' pool (the matrix is a pre-specified enzyme set of 5-26 ECs; all-zero features are
# dropped and listed), no PAM / bootstrap stages, and the assignments and fitted proportions of EVERY K are written so that the
# K selection (main.py, step-25 logic) and the characterisation need only the CSVs.
#   Rscript dmm_enzyme.R <counts.tsv> <out_dir> <k_max> <threads> <seed> [<prior_fits.rds>]
# counts.tsv: features (rows, first column = feature id) x samples (columns), integer counts.
# Step 6.2 (2026-12-15): optional 6th argument = the dmm_fits_all_K.rds of an earlier run on the SAME counts matrix; its fits
# (K = 1..length) are reused unchanged and only K = length+1 .. k_max are fitted (dmn(M, k, seed = seed + k), as before). The
# sample order of the prior fits is checked against the matrix before reuse.
suppressPackageStartupMessages({ library(DirichletMultinomial); library(parallel) })
args <- commandArgs(trailingOnly = TRUE)
if (!(length(args) %in% c(5, 6))) stop("usage: dmm_enzyme.R counts.tsv out_dir k_max threads seed [prior_fits.rds]")
counts_path <- args[1]; out <- args[2]; k_max <- as.integer(args[3]); threads <- as.integer(args[4]); seed <- as.integer(args[5])
prior_path <- if (length(args) == 6) args[6] else ""
dir.create(out, showWarnings = FALSE, recursive = TRUE)
set.seed(seed)

X <- read.delim(counts_path, check.names = FALSE, row.names = 1)
X <- as.matrix(X); storage.mode(X) <- "numeric"
zero_feat <- rowSums(X) == 0
if (any(zero_feat)) cat("features with zero total dropped:", paste(rownames(X)[zero_feat], collapse = ", "), "\n")
X <- X[!zero_feat, , drop = FALSE]
zero_samp <- colSums(X) == 0
if (any(zero_samp)) cat("samples with zero total excluded from the fit:", sum(zero_samp), "\n")
M <- t(X[, !zero_samp, drop = FALSE])                   # samples x features
storage.mode(M) <- "integer"
write.csv(data.frame(feature = rownames(X), total = rowSums(X)), file.path(out, "features_used.csv"), row.names = FALSE)
cat(sprintf("matrix: %d samples x %d features; seed %d; K = 1..%d\n", nrow(M), ncol(M), seed, k_max))

# ---- DMM for K = 1..k_max (resumable) ----
fits_path <- file.path(out, "dmm_fits_all_K.rds")
if (file.exists(fits_path)) {
  fits <- readRDS(fits_path); cat("reusing", fits_path, "\n")
} else {
  prior <- list()
  if (nzchar(prior_path) && file.exists(prior_path)) {
    prior <- readRDS(prior_path)
    if (!identical(rownames(mixture(prior[[1]])), rownames(M))) stop("prior fits were made on a different sample set / order: ", prior_path)
    prior <- prior[seq_len(min(length(prior), k_max))]
    cat(sprintf("reusing %d prior fits (K = 1..%d) from %s\n", length(prior), length(prior), prior_path))
  }
  todo <- setdiff(seq_len(k_max), seq_along(prior))
  new <- if (length(todo)) mclapply(todo, function(k) dmn(M, k, verbose = FALSE, seed = seed + k), mc.cores = min(threads, length(todo))) else list()
  bad <- sapply(new, function(f) inherits(f, "try-error") || is.null(f))
  if (any(bad)) stop("dmn failed for K = ", paste(todo[bad], collapse = ","))
  fits <- c(prior, new)
  saveRDS(fits, fits_path)
}
fit_tab <- data.frame(K = seq_len(k_max), laplace = sapply(fits, laplace), bic = sapply(fits, BIC), aic = sapply(fits, AIC),
                      n_samples = nrow(M), n_features = ncol(M))
write.csv(fit_tab, file.path(out, "dmm_fit_statistics.csv"), row.names = FALSE)

# ---- assignments (max posterior) and posterior max for every K; fitted proportions ----
assign <- data.frame(sample_name = rownames(M), stringsAsFactors = FALSE)
pmax_tab <- data.frame(sample_name = rownames(M), stringsAsFactors = FALSE)
fitted_rows <- list()
for (k in seq_len(k_max)) {
  post <- mixture(fits[[k]])
  cl <- apply(post, 1, which.max)
  assign[[paste0("K", k)]] <- paste0("EM", cl)
  pmax_tab[[paste0("K", k)]] <- apply(post, 1, max)
  alpha <- fitted(fits[[k]])                            # features x K
  expected <- sweep(alpha, 2, colSums(alpha), "/")
  for (j in seq_len(k)) fitted_rows[[length(fitted_rows) + 1]] <- data.frame(K = k, component = paste0("EM", j), feature = rownames(alpha),
                                                                              alpha = alpha[, j], expected_proportion = expected[, j], n_samples = sum(cl == j))
}
write.csv(assign, file.path(out, "assignments_all_K.csv"), row.names = FALSE)
write.csv(pmax_tab, file.path(out, "posterior_max_all_K.csv"), row.names = FALSE)
write.csv(do.call(rbind, fitted_rows), file.path(out, "fitted_all_K.csv"), row.names = FALSE)
cat(sprintf("done: laplace by K = %s; sizes at K=%d: %s\n", paste(round(fit_tab$laplace), collapse = "/"), k_max, paste(table(assign[[paste0("K", k_max)]]), collapse = "/")))

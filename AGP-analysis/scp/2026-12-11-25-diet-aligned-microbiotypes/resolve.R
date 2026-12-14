#!/usr/bin/env Rscript
# Diet-aligned resolution of the DMM microbiotypes.
#   Rscript resolve.R <dmm_fits_all_K.rds> <ffq.csv> <out_dir> <seed> <threshold>
# ffq.csv: sample_name, upf_quartile (Q1..Q4, cut WITHIN ffq_protocol by main.py - the UPF share is not comparable across
#          the V4 / V5 / mexico-V5 instruments), hei_quartile (Q1..Q4 or ""), ffq_protocol, year_bin, bloom_pct, log10_depth
# For each K the saved DMM fit gives every cohort sample its component (max posterior). Among FFQ respondents the
# UPF extremes (Q1 vs Q4) are cross-tabulated with the components; separation metrics are computed on a random
# half (selection half) and reported on the other half (validation half). The adjusted test is a multinomial
# likelihood-ratio test of upf_quartile with ffq_protocol, year_bin, bloom_pct and log10_depth as covariates.
# K* = the smallest K whose selection-half separation is >= threshold x the best K's. Components are then merged by
# UPF profile (Q4:Q1 odds ratio) into three groups: UPF-high (OR >= 1.5), UPF-low (OR <= 1/1.5), neutral - the
# final microbiotypes.
suppressPackageStartupMessages({ library(DirichletMultinomial); library(nnet) })
args <- commandArgs(trailingOnly = TRUE)
if (length(args) != 5) stop("usage: resolve.R fits.rds ffq.csv out_dir seed threshold")
fits <- readRDS(args[1]); ffq <- read.csv(args[2], colClasses = "character"); out <- args[3]
seed <- as.integer(args[4]); thr <- as.numeric(args[5])
dir.create(out, showWarnings = FALSE, recursive = TRUE)
set.seed(seed)
ffq$bloom_pct <- as.numeric(ffq$bloom_pct); ffq$log10_depth <- as.numeric(ffq$log10_depth)
ext <- ffq[ffq$upf_quartile %in% c("Q1", "Q4"), ]
half <- sample(c(TRUE, FALSE), nrow(ext), replace = TRUE)
ext$half <- ifelse(half, "selection", "validation")
cat(sprintf("FFQ respondents %d; UPF Q1+Q4 %d (selection %d, validation %d)\n", nrow(ffq), nrow(ext), sum(half), sum(!half)))

# Cramer's V of a contingency table from the uncorrected chi-square statistic; 0 when either dimension has fewer than two levels.
cramers_v <- function(tab) { if (any(dim(tab) < 2)) return(0); chi <- suppressWarnings(chisq.test(tab, correct = FALSE)$statistic); sqrt(as.numeric(chi) / (sum(tab) * (min(dim(tab)) - 1))) }
# Diet alignment of one DMM solution: cross-tabulate the components of the samples in `sub` against UPF Q1 / Q4 and return a named
# vector c(cramers_v, max_or, min_or, share_polarised, p_chisq); ORs are Q4:Q1 odds per component relative to the overall odds (0.5 added),
# share_polarised = share of the Q1+Q4 samples sitting in the most Q4- and the most Q1-enriched component. Degenerate values when < 2 components.
metrics_for <- function(assign, sub) {
  # assign: named vector sample -> component; sub: data frame with sample_name, upf_quartile
  comp <- assign[sub$sample_name]; ok <- !is.na(comp)
  tab <- table(factor(comp[ok]), factor(sub$upf_quartile[ok], levels = c("Q1", "Q4")))
  if (nrow(tab) < 2) return(c(cramers_v = 0, max_or = 1, min_or = 1, share_polarised = NA, p_chisq = 1))
  or <- ((tab[, "Q4"] + 0.5) / (tab[, "Q1"] + 0.5)) / ((sum(tab[, "Q4"]) + 0.5) / (sum(tab[, "Q1"]) + 0.5))
  # share of all Q1+Q4 samples that sit in the most Q4-enriched and the most Q1-enriched component
  pol <- c(names(which.max(or)), names(which.min(or)))
  share <- sum(tab[rownames(tab) %in% pol, ]) / sum(tab)
  c(cramers_v = cramers_v(tab), max_or = max(or), min_or = min(or), share_polarised = share,
    p_chisq = suppressWarnings(chisq.test(tab, correct = FALSE)$p.value))
}

assignments <- lapply(fits, function(f) { p <- mixture(f); a <- apply(p, 1, which.max); names(a) <- rownames(p); a })
rows <- list()
for (k in seq_along(fits)) {
  a <- assignments[[k]]
  ms <- metrics_for(a, ext[ext$half == "selection", ]); mv <- metrics_for(a, ext[ext$half == "validation", ])
  # adjusted test: multinomial component ~ upf extreme + ffq_protocol + year_bin + bloom + depth, likelihood-ratio vs without UPF (selection half)
  s <- ext[ext$half == "selection", ]; s$comp <- factor(a[s$sample_name]); s <- s[!is.na(s$comp), ]
  p_adj <- NA
  if (k > 1 && nlevels(droplevels(s$comp)) > 1) {
    m1 <- tryCatch(multinom(comp ~ upf_quartile + ffq_protocol + year_bin + bloom_pct + log10_depth, data = s, trace = FALSE, maxit = 500), error = function(e) NULL)
    m0 <- tryCatch(multinom(comp ~ ffq_protocol + year_bin + bloom_pct + log10_depth, data = s, trace = FALSE, maxit = 500), error = function(e) NULL)
    if (!is.null(m1) && !is.null(m0)) p_adj <- pchisq(2 * (logLik(m1) - logLik(m0)), df = attr(logLik(m1), "df") - attr(logLik(m0), "df"), lower.tail = FALSE)
  }
  rows[[k]] <- data.frame(K = k, laplace = laplace(fits[[k]]), t(ms), t(setNames(mv, paste0("val_", names(mv)))), p_adjusted_selection = as.numeric(p_adj))
}
tab <- do.call(rbind, rows)
# assignments for every K, and UPF / HEI quartile cross-tabs per K (all FFQ respondents) - to inspect low-K solutions
allk <- data.frame(sample_name = names(assignments[[1]]))
for (k in seq_along(fits)) allk[[paste0("K", k)]] <- paste0("MT", assignments[[k]][allk$sample_name])
write.csv(allk, file.path(out, "assignments_all_K.csv"), row.names = FALSE)
xk <- list()
for (k in 2:length(fits)) {
  comp <- paste0("MT", assignments[[k]][ffq$sample_name])
  for (v in c("upf_quartile", "hei_quartile")) {
    q <- ffq[[v]]; okq <- q != ""
    ct <- table(factor(comp[okq], levels = paste0("MT", seq_len(k))), q[okq])
    pct <- round(100 * sweep(ct, 2, colSums(ct), "/"), 1)      # % of each quartile falling in the component
    df <- data.frame(K = k, variable = v, component = rownames(ct), n_component_ffq = as.integer(rowSums(ct)), as.data.frame.matrix(pct), check.names = FALSE)
    xk[[length(xk) + 1]] <- df
  }
}
write.csv(do.call(rbind, xk), file.path(out, "crosstab_quartiles_by_component_all_K.csv"), row.names = FALSE)
best <- max(tab$cramers_v[tab$K > 1])
tab$reaches_threshold <- tab$K > 1 & tab$cramers_v >= thr * best
k_star <- min(tab$K[tab$reaches_threshold])
tab$chosen <- tab$K == k_star
write.csv(tab, file.path(out, "k_selection_upf.csv"), row.names = FALSE)

# merge map at K*: component -> UPF-high / UPF-low / neutral by Q4:Q1 odds ratio on ALL Q1+Q4 respondents
a <- assignments[[k_star]]
comp_all <- a[ext$sample_name]; ok <- !is.na(comp_all)
t_all <- table(factor(comp_all[ok], levels = seq_len(k_star)), factor(ext$upf_quartile[ok], levels = c("Q1", "Q4")))
or_all <- ((t_all[, "Q4"] + 0.5) / (t_all[, "Q1"] + 0.5)) / ((sum(t_all[, "Q4"]) + 0.5) / (sum(t_all[, "Q1"]) + 0.5))
se <- sqrt(1 / (t_all[, "Q4"] + 0.5) + 1 / (t_all[, "Q1"] + 0.5) + 1 / (sum(t_all[, "Q4"]) + 0.5) + 1 / (sum(t_all[, "Q1"]) + 0.5))
group <- ifelse(or_all >= 1.5, "UPF-high", ifelse(or_all <= 1 / 1.5, "UPF-low", "neutral"))
merge_map <- data.frame(component = paste0("MT", seq_len(k_star)), n_cohort = as.numeric(table(factor(a, levels = seq_len(k_star)))),
                        n_Q1 = as.numeric(t_all[, "Q1"]), n_Q4 = as.numeric(t_all[, "Q4"]), or_Q4_vs_Q1 = as.numeric(or_all),
                        or_lo95 = as.numeric(exp(log(or_all) - 1.96 * se)), or_hi95 = as.numeric(exp(log(or_all) + 1.96 * se)), microbiotype = group)
write.csv(merge_map, file.path(out, "merge_map.csv"), row.names = FALSE)

# final labels for every cohort sample, with posterior of the merged group
post <- mixture(fits[[k_star]])
grp_post <- sapply(unique(group), function(g) rowSums(post[, group == g, drop = FALSE]))
if (is.null(dim(grp_post))) grp_post <- matrix(grp_post, ncol = 1, dimnames = list(rownames(post), unique(group)))
final <- data.frame(sample_name = rownames(post), dmm_component = paste0("MT", a[rownames(post)]), microbiotype = group[a[rownames(post)]],
                    microbiotype_posterior = apply(grp_post, 1, max), stringsAsFactors = FALSE)
write.csv(final, file.path(out, "sample_microbiotype_final.csv"), row.names = FALSE)

# all-quartile and HEI cross-tabs on the final microbiotypes (FFQ respondents)
ffq$microbiotype <- final$microbiotype[match(ffq$sample_name, final$sample_name)]
f2 <- ffq[!is.na(ffq$microbiotype), ]
ct_upf <- table(f2$upf_quartile, f2$microbiotype); ct_hei <- table(f2$hei_quartile[f2$hei_quartile != ""], f2$microbiotype[f2$hei_quartile != ""])
write.csv(as.data.frame.matrix(ct_upf), file.path(out, "crosstab_upf_quartile_by_microbiotype.csv"))
write.csv(as.data.frame.matrix(ct_hei), file.path(out, "crosstab_hei_quartile_by_microbiotype.csv"))
p_upf <- suppressWarnings(chisq.test(ct_upf)$p.value); p_hei <- if (all(dim(ct_hei) >= 2)) suppressWarnings(chisq.test(ct_hei)$p.value) else NA
# validation-half test of the final grouping (UPF Q1 vs Q4)
v <- ext[ext$half == "validation", ]; v$mt <- final$microbiotype[match(v$sample_name, final$sample_name)]
tv <- table(v$mt, v$upf_quartile); p_val <- if (all(dim(tv) >= 2)) suppressWarnings(chisq.test(tv)$p.value) else NA
write.csv(as.data.frame.matrix(tv), file.path(out, "validation_half_final_by_upf_extreme.csv"))
writeLines(c(sprintf("K_star=%d", k_star), sprintf("best_cramers_v=%.4f", best), sprintf("p_upf_all_quartiles=%.3g", p_upf),
             sprintf("p_hei_all_quartiles=%.3g", p_hei), sprintf("p_validation_half_Q1Q4=%.3g", p_val), sprintf("cramers_v_hei=%.4f", if (all(dim(ct_hei) >= 2)) cramers_v(ct_hei) else NA)),
           file.path(out, "summary.txt"))
cat(sprintf("K*=%d groups=%s p_upf=%.3g p_hei=%.3g p_validation=%.3g\n", k_star, paste(names(table(group)), table(group), sep = ":", collapse = ","), p_upf, p_hei, p_val))

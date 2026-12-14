#!/usr/bin/env Rscript
# Cohort comparison step 3 - MMUPHin across the melanoma cohorts.
#   Rscript mmuphin.R <genus_merged.csv (genus x sample relative abundance)> <meta.csv (sample_id, cohort, responder)> <out_dir> <k_max> <threads>
# 1. adjust_batch (batch = cohort, no covariate: unsupervised; the response label is deliberately NOT protected so that the
#    classifier downstream cannot profit from a cohort-specific response rate being encoded) -> adjusted relative abundances.
# 2. PERMANOVA (Bray-Curtis, 999 permutations) of cohort before and after adjustment.
# 3. discrete_discover (MMUPHin): per-cohort prediction strength of K = 2..k_max clusters (internal) and how well each
#    cohort's clusters are predicted from the other cohorts' clusterings (external), on the ADJUSTED profiles; the McCulloch
#    2022 question "is there discrete structure shared across cohorts?".
suppressPackageStartupMessages({ library(MMUPHin); library(vegan); library(fpc) })
args <- commandArgs(trailingOnly = TRUE)
X <- as.matrix(read.csv(args[1], row.names = 1, check.names = FALSE)); meta <- read.csv(args[2], row.names = 1, stringsAsFactors = FALSE)
out <- args[3]; k_max <- as.integer(args[4]); threads <- as.integer(args[5])
dir.create(out, showWarnings = FALSE, recursive = TRUE)
stopifnot(all(colnames(X) == rownames(meta)))
meta$cohort <- factor(meta$cohort)
cat(sprintf("genera %d, samples %d, cohorts %s\n", nrow(X), ncol(X), paste(levels(meta$cohort), collapse = "/")))

adj <- adjust_batch(feature_abd = X, batch = "cohort", data = meta, control = list(verbose = FALSE, diagnostic_plot = NULL))
Xa <- adj$feature_abd_adj
write.csv(data.frame(genus = rownames(Xa), Xa, check.names = FALSE), file.path(out, "genus_merged_adjusted.csv"), row.names = FALSE)

D0 <- vegdist(t(X), method = "bray"); D1 <- vegdist(t(Xa), method = "bray")
set.seed(20261214)
p0 <- adonis2(D0 ~ cohort, data = meta, permutations = 999); p1 <- adonis2(D1 ~ cohort, data = meta, permutations = 999)
lab <- meta[!is.na(meta$responder), ]; 
set.seed(20261214)
r0 <- adonis2(as.dist(as.matrix(D0)[rownames(lab), rownames(lab)]) ~ cohort + responder, data = lab, permutations = 999, by = "margin")
r1 <- adonis2(as.dist(as.matrix(D1)[rownames(lab), rownames(lab)]) ~ cohort + responder, data = lab, permutations = 999, by = "margin")
perm <- rbind(data.frame(stage = "before", term = "cohort", R2 = p0$R2[1], F = p0$F[1], p = p0$`Pr(>F)`[1], n = ncol(X)),
              data.frame(stage = "after", term = "cohort", R2 = p1$R2[1], F = p1$F[1], p = p1$`Pr(>F)`[1], n = ncol(X)),
              data.frame(stage = "before", term = rownames(r0)[1:2], R2 = r0$R2[1:2], F = r0$F[1:2], p = r0$`Pr(>F)`[1:2], n = nrow(lab)),
              data.frame(stage = "after", term = rownames(r1)[1:2], R2 = r1$R2[1:2], F = r1$F[1:2], p = r1$`Pr(>F)`[1:2], n = nrow(lab)))
write.csv(perm, file.path(out, "permanova_cohort_response.csv"), row.names = FALSE)
print(perm)

# PCoA coordinates before / after for the figure
pc0 <- cmdscale(D0, k = 2, eig = TRUE); pc1 <- cmdscale(D1, k = 2, eig = TRUE)
write.csv(data.frame(sample_id = colnames(X), cohort = meta$cohort, responder = meta$responder,
                     pco1_before = pc0$points[, 1], pco2_before = pc0$points[, 2], pco1_after = pc1$points[, 1], pco2_after = pc1$points[, 2],
                     var1_before = pc0$eig[1] / sum(pmax(pc0$eig, 0)), var2_before = pc0$eig[2] / sum(pmax(pc0$eig, 0)),
                     var1_after = pc1$eig[1] / sum(pmax(pc1$eig, 0)), var2_after = pc1$eig[2] / sum(pmax(pc1$eig, 0))),
          file.path(out, "pcoa_before_after.csv"), row.names = FALSE)

# discrete structure
set.seed(20261214)
dd <- discrete_discover(D = D1, batch = "cohort", data = meta, control = list(k_max = k_max, M = 30, verbose = FALSE, diagnostic_plot = NULL))
# per cohort column j of the discrete_discover result: a long data frame with K = 2..k_max and the internal / external
# mean and SE (adjusted distances)
res <- do.call(rbind, lapply(seq_len(ncol(dd$internal_mean)), function(j) data.frame(
  cohort = colnames(dd$internal_mean)[j], K = seq_len(nrow(dd$internal_mean)) + 1,
  internal_mean = dd$internal_mean[, j], internal_se = dd$internal_se[, j], external_mean = dd$external_mean[, j], external_se = dd$external_se[, j])))
write.csv(res, file.path(out, "discrete_structure.csv"), row.names = FALSE)
print(res)
# the same on the UNadjusted distances, as a check that adjustment did not create structure
set.seed(20261214)
dd0 <- discrete_discover(D = D0, batch = "cohort", data = meta, control = list(k_max = k_max, M = 30, verbose = FALSE, diagnostic_plot = NULL))
# per cohort column j of the unadjusted discrete_discover result: the same long data frame (unadjusted distances)
res0 <- do.call(rbind, lapply(seq_len(ncol(dd0$internal_mean)), function(j) data.frame(
  cohort = colnames(dd0$internal_mean)[j], K = seq_len(nrow(dd0$internal_mean)) + 1,
  internal_mean = dd0$internal_mean[, j], internal_se = dd0$internal_se[, j], external_mean = dd0$external_mean[, j], external_se = dd0$external_se[, j])))
write.csv(res0, file.path(out, "discrete_structure_unadjusted.csv"), row.names = FALSE)
cat("mmuphin.R done\n")

#!/usr/bin/env Rscript
# McCulloch et al. 2022 style analysis of the AGP genus table.
#   Rscript mcculloch.R <genus_counts.tsv> <feature_filter.csv> <meta.csv> <out_dir> <threads> <phenograph_k> <permutations>
# meta.csv: sample_name, microbiotype (final, step 25), dmm_component, upf_quartile, hei_quartile, year_bin, bloom_pct, log10_depth
suppressPackageStartupMessages({ library(uwot); library(Rphenograph); library(vegan); library(ComplexHeatmap); library(circlize); library(igraph) })
args <- commandArgs(trailingOnly = TRUE)
if (length(args) != 7) stop("usage: mcculloch.R counts.tsv feature_filter.csv meta.csv out_dir threads k permutations")
counts_path <- args[1]; filt_path <- args[2]; meta_path <- args[3]; out <- args[4]
threads <- as.integer(args[5]); k_pg <- as.integer(args[6]); nperm <- as.integer(args[7])
dir.create(out, showWarnings = FALSE, recursive = TRUE)

# Adjusted Rand index (Hubert & Arabie 1985) of two labellings a and b of the same samples; 1 when the expected and maximum index coincide.
ari <- function(a, b) { tab <- table(a, b); n <- sum(tab); sij <- sum(choose(tab, 2)); sa <- sum(choose(rowSums(tab), 2)); sb <- sum(choose(colSums(tab), 2))
  e <- sa * sb / choose(n, 2); m <- (sa + sb) / 2; if (m == e) 1 else (sij - e) / (m - e) }

# ---- 1. ppm matrix on the step-23 feature set (kept genera + "other"), log2(ppm + 1) as in JAMS ----
X <- as.matrix(read.delim(counts_path, check.names = FALSE, row.names = 1)); storage.mode(X) <- "numeric"
filt <- read.csv(filt_path, colClasses = c("character", "numeric", "logical"))
keep <- filt$lineage[filt$kept]
M <- rbind(X[keep, , drop = FALSE], other = colSums(X[setdiff(rownames(X), keep), , drop = FALSE]))
ppm <- t(M) / colSums(M) * 1e6                       # samples x features
L2 <- log2(ppm + 1)
meta <- read.csv(meta_path, colClasses = "character")
meta <- meta[match(rownames(ppm), meta$sample_name), ]
stopifnot(all(meta$sample_name == rownames(ppm)))
write.csv(data.frame(sample_name = rownames(ppm), round(ppm, 2), check.names = FALSE), file.path(out, "genus_ppm.csv"), row.names = FALSE)

# ---- 2. tUMAP (JAMS plot_Ordination defaults: uwot::tumap, n_neighbors 15, init spca, seed 2138) ----
set.seed(2138)
emb <- uwot::tumap(L2, n_components = 2, n_neighbors = min(nrow(L2) - 1, 15), init = "spca", n_threads = threads, verbose = FALSE, ret_model = TRUE)
coords <- data.frame(sample_name = rownames(ppm), tumap1 = emb$embedding[, 1], tumap2 = emb$embedding[, 2])
if (file.exists(file.path(out, "tumap_model.uwot"))) file.remove(file.path(out, "tumap_model.uwot"))   # a failed earlier run leaves the file; save_uwot refuses to overwrite
uwot::save_uwot(emb, file.path(out, "tumap_model.uwot"), unload = TRUE)

# ---- 3. Phenograph (Levine et al. 2015; Rphenograph 0.99.1, k = k_pg) on the same matrix ----
set.seed(2138)
pg <- Rphenograph(L2, k = k_pg)
pg_cl <- as.integer(membership(pg[[2]]))
names(pg_cl) <- rownames(ppm)
coords$phenograph <- paste0("PG", pg_cl[coords$sample_name])
# when step 25 found no diet-shifted type (one level), every grouping below uses the DMM component instead
if (length(unique(meta$microbiotype)) < 2) { message("microbiotype has one level - using dmm_component as the grouping"); meta$microbiotype <- meta$dmm_component }
coords$microbiotype <- meta$microbiotype; coords$dmm_component <- meta$dmm_component; coords$upf_quartile <- meta$upf_quartile
write.csv(coords, file.path(out, "tumap_coordinates_clusters.csv"), row.names = FALSE)
pg_sizes <- sort(table(coords$phenograph), decreasing = TRUE)
agree <- data.frame(comparison = c("phenograph_vs_dmm_component", "phenograph_vs_final_microbiotype"),
                    ari = c(ari(coords$phenograph, coords$dmm_component), ari(coords$phenograph, coords$microbiotype)),
                    n_phenograph_clusters = length(pg_sizes), modularity = modularity(pg[[2]]))
write.csv(agree, file.path(out, "cluster_agreement.csv"), row.names = FALSE)
write.csv(as.data.frame.matrix(table(coords$phenograph, coords$microbiotype)), file.path(out, "crosstab_phenograph_by_microbiotype.csv"))

# ---- 4. PERMANOVA (adonis2, Bray-Curtis on log2 ppm as JAMS, 999 perms): microbiotype + technical covariates ----
d <- vegdist(L2, method = "bray")
ok <- meta$year_bin != "" & meta$year_bin != "unknown"
md <- meta[ok, ]; md$bloom_pct <- as.numeric(md$bloom_pct); md$log10_depth <- as.numeric(md$log10_depth); md$year_bin <- factor(md$year_bin); md$microbiotype <- factor(md$microbiotype)
dd <- as.dist(as.matrix(d)[ok, ok])
set.seed(2138)
fit <- adonis2(dd ~ microbiotype + year_bin + bloom_pct + log10_depth, data = md, permutations = nperm, by = "margin", parallel = threads)
res <- data.frame(term = rownames(fit), df = fit$Df, R2 = fit$R2, F = fit$F, p = fit$`Pr(>F)`, n = sum(ok))
write.csv(res, file.path(out, "permanova_microbiotype.csv"), row.names = FALSE)
rm(d, dd); invisible(gc())

# ---- 5. per-genus Mann-Whitney U + log2FC of geometric mean (ppm + 1), each microbiotype vs the rest (JAMS arithmetic) ----
types <- sort(unique(meta$microbiotype))
feat <- setdiff(colnames(ppm), "other")
rows <- list()
for (t in types) {
  g1 <- meta$microbiotype == t
  gm1 <- exp(colMeans(log(ppm[g1, feat, drop = FALSE] + 1))); gm2 <- exp(colMeans(log(ppm[!g1, feat, drop = FALSE] + 1)))
  l2fc <- log2(gm1 / gm2)
  p <- vapply(feat, function(f) suppressWarnings(wilcox.test(ppm[g1, f], ppm[!g1, f])$p.value), numeric(1))
  rows[[t]] <- data.frame(microbiotype = t, feature = feat, genus = sub(".*;", "", feat), geom_mean_ppm_in = gm1, geom_mean_ppm_out = gm2,
                          log2fc = l2fc, p_mwu = p, q_bh = p.adjust(p, "BH"), prevalence_in = colMeans(ppm[g1, feat, drop = FALSE] > 0))
}
mwu <- do.call(rbind, rows); rownames(mwu) <- NULL
write.csv(mwu, file.path(out, "mwu_log2fc_by_microbiotype.csv"), row.names = FALSE)

# ---- 6. ComplexHeatmap of the most discriminating genera (q < 0.01, |log2FC| >= 1; top 15 per type by |log2FC|) ----
sel <- mwu[mwu$q_bh < 0.01 & abs(mwu$log2fc) >= 1, ]
sel <- do.call(rbind, lapply(split(sel, sel$microbiotype), function(s) head(s[order(-abs(s$log2fc)), ], 15)))
feats <- unique(sel$feature)
if (length(feats) >= 2) {
  mat <- sapply(types, function(t) mwu$log2fc[mwu$microbiotype == t][match(feats, mwu$feature[mwu$microbiotype == t])])
  rownames(mat) <- sub(".*;", "", feats); colnames(mat) <- types
  for (dev_ in c("pdf", "svg")) {   # 2026-12-14: every figure as PDF and SVG (text kept as text)
    f_ <- file.path(out, paste0("heatmap_log2fc_microbiotype.", dev_))
    if (dev_ == "pdf") pdf(f_, width = 6, height = 3 + 0.22 * nrow(mat)) else svg(f_, width = 6, height = 3 + 0.22 * nrow(mat))
    print(Heatmap(mat, name = "log2FC\n(geom. mean ppm+1)", col = colorRamp2(c(-4, 0, 4), c("#2166ac", "white", "#b2182b")), cluster_columns = FALSE,
                  row_names_gp = gpar(fontsize = 7), column_title = "Genera discriminating the microbiotypes (MWU q < 0.01, |log2FC| >= 1)"))
    dev.off()
  }
}
# tUMAP figures
# Colour palette for a factor-like vector f: list(col = one rainbow colour per element, lev = the levels, colv = one colour per level), for plots and legends.
pal <- function(f) { f <- factor(f); list(col = rainbow(nlevels(f), v = 0.8)[as.integer(f)], lev = levels(f), colv = rainbow(nlevels(f), v = 0.8)) }
for (dev_ in c("pdf", "svg")) {   # 2026-12-14: every figure as PDF and SVG (text kept as text)
  f_ <- file.path(out, paste0("tumap_microbiotype_phenograph_upf.", dev_))
  if (dev_ == "pdf") pdf(f_, width = 15, height = 5) else svg(f_, width = 15, height = 5)
  par(mfrow = c(1, 3), mar = c(4, 4, 3, 1))
  for (what in c("microbiotype", "phenograph", "upf_quartile")) {
    v <- coords[[what]]; v[v == ""] <- NA
    p <- pal(v); plot(coords$tumap1, coords$tumap2, pch = 16, cex = 0.35, col = ifelse(is.na(v), "grey85", p$col), xlab = "tUMAP 1", ylab = "tUMAP 2", main = what)
    if (length(p$lev) <= 12) legend("topright", legend = p$lev, col = p$colv, pch = 16, cex = 0.7, bty = "n")
  }
  dev.off()
}
cat(sprintf("phenograph_clusters=%d ari_vs_dmm=%.3f ari_vs_final=%.3f permanova_R2_microbiotype=%.4f n_sig_features=%d\n",
            length(pg_sizes), agree$ari[1], agree$ari[2], res$R2[res$term == "microbiotype"], sum(mwu$q_bh < 0.01 & abs(mwu$log2fc) >= 1)))

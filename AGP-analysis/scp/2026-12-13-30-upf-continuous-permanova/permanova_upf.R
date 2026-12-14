#!/usr/bin/env Rscript
# PERMANOVA of one distance matrix against a diet term + technical covariates (vegan::adonis2).
# Called by main.py:
#   Rscript permanova_upf.R dm  <distance-matrix.tsv> <model_input.csv> <formula-rhs> <permutations> <threads> <seed> <out.csv>
#   Rscript permanova_upf.R ppm <genus_ppm.csv>       <model_input.csv> <formula-rhs> <permutations> <threads> <seed> <out.csv>
# "dm": QIIME 2 export (square, header row + first column = sample IDs). "ppm": step-26 genus_ppm.csv (samples x features,
# parts per million) -> Bray-Curtis on log2(ppm + 1) over the model's samples only (vegdist, as step 26 did on the whole cohort).
suppressPackageStartupMessages(library(vegan))
args <- commandArgs(trailingOnly = TRUE)
if (length(args) != 8) stop("usage: permanova_upf.R dm|ppm matrix.file model_input.csv formula permutations threads seed out.csv")
kind <- args[1]; mat_path <- args[2]; md_path <- args[3]; rhs <- args[4]
nperm <- as.integer(args[5]); threads <- as.integer(args[6]); seed <- as.integer(args[7]); out <- args[8]

md <- read.csv(md_path, check.names = FALSE, colClasses = "character")
for (v in c("upf_pct_energy", "hei_total", "bloom_pct", "log10_depth")) md[[v]] <- as.numeric(md[[v]])
md$ffq_protocol <- factor(md$ffq_protocol); md$year_bin <- factor(md$year_bin)
md$upf_q4 <- factor(md$upf_q4, levels = c("Q1-Q3", "Q4"))
terms <- all.vars(as.formula(paste("~", rhs)))
keep <- complete.cases(md[, terms, drop = FALSE])
md <- md[keep, , drop = FALSE]

if (kind == "dm") {
  hdr <- scan(mat_path, what = "character", nlines = 1, sep = "\t", quiet = TRUE)[-1]
  dm <- matrix(scan(mat_path, what = "", skip = 1, sep = "\t", quiet = TRUE), ncol = length(hdr) + 1, byrow = TRUE)
  ids <- dm[, 1]; dm <- dm[, -1]; storage.mode(dm) <- "numeric"
  dimnames(dm) <- list(ids, hdr)
  common <- intersect(md$sample_name, ids)
  md <- md[match(common, md$sample_name), ]
  d <- as.dist(dm[common, common]); rm(dm); invisible(gc())
} else if (kind == "ppm") {
  ppm <- read.csv(mat_path, check.names = FALSE, row.names = 1)
  common <- intersect(md$sample_name, rownames(ppm))
  md <- md[match(common, md$sample_name), ]
  d <- vegdist(log2(as.matrix(ppm[common, , drop = FALSE]) + 1), method = "bray"); rm(ppm); invisible(gc())
} else stop("kind must be dm or ppm")

set.seed(seed)
ctrl <- how(nperm = nperm)
f <- as.formula(paste("d ~", rhs))
fit_margin <- adonis2(f, data = md, permutations = ctrl, by = "margin", parallel = threads)
fit_model <- adonis2(f, data = md, permutations = ctrl, by = NULL, parallel = threads)
res <- rbind(
  data.frame(by = "margin", term = rownames(fit_margin), df = fit_margin$Df, sum_sq = fit_margin$SumOfSqs,
             R2 = fit_margin$R2, F = fit_margin$F, p = fit_margin$`Pr(>F)`, row.names = NULL),
  data.frame(by = "model", term = rownames(fit_model), df = fit_model$Df, sum_sq = fit_model$SumOfSqs,
             R2 = fit_model$R2, F = fit_model$F, p = fit_model$`Pr(>F)`, row.names = NULL))
res$n_samples <- length(common); res$n_dropped_missing_covariate <- sum(!keep); res$permutations <- nperm
write.csv(res, out, row.names = FALSE)
cat(sprintf("%s n=%d model_R2=%.4f first_term_R2=%.4f p=%.3f\n", basename(out), length(common), fit_model$R2[1], fit_margin$R2[1], fit_margin$`Pr(>F)`[1]))

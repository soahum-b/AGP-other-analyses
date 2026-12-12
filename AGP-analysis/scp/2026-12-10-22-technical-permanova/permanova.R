#!/usr/bin/env Rscript
# PERMANOVA of one distance matrix against the technical covariates (vegan::adonis2).
# Called by main.py:  Rscript permanova.R <distance-matrix.tsv> <metadata.tsv> <formula-rhs> <permutations> <threads> <out.csv>
# The distance matrix TSV is the QIIME 2 export (square, header row + first column = sample IDs, read as text).
suppressPackageStartupMessages(library(vegan))
args <- commandArgs(trailingOnly = TRUE)
if (length(args) != 6) stop("usage: permanova.R dm.tsv md.tsv formula permutations threads out.csv")
dm_path <- args[1]; md_path <- args[2]; rhs <- args[3]
nperm <- as.integer(args[4]); threads <- as.integer(args[5]); out <- args[6]

md <- read.delim(md_path, check.names = FALSE, colClasses = "character", na.strings = c("", "NA", "unknown"))
names(md)[1] <- "sample_id"
md$collection_year <- factor(md$collection_year)
for (v in c("bloom_pct", "log10_depth")) md[[v]] <- as.numeric(md[[v]])
terms <- all.vars(as.formula(paste("~", rhs)))
keep <- complete.cases(md[, terms, drop = FALSE])
md <- md[keep, , drop = FALSE]

hdr <- scan(dm_path, what = "character", nlines = 1, sep = "\t", quiet = TRUE)[-1]
dm <- matrix(scan(dm_path, what = "", skip = 1, sep = "\t", quiet = TRUE), ncol = length(hdr) + 1, byrow = TRUE)
ids <- dm[, 1]; dm <- dm[, -1]; storage.mode(dm) <- "numeric"
dimnames(dm) <- list(ids, hdr)
common <- intersect(md$sample_id, ids)
md <- md[match(common, md$sample_id), ]
d <- as.dist(dm[common, common])
rm(dm); invisible(gc())

set.seed(20261210)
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
cat(sprintf("n=%d dropped=%d model_R2=%.4f\n", length(common), sum(!keep), fit_model$R2[1]))

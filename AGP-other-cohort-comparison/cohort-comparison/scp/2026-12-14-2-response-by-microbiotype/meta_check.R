#!/usr/bin/env Rscript
# Cohort comparison step 2 - cross-check of the hand-coded DerSimonian-Laird meta-analysis with metafor::rma(method = "DL").
#   Rscript meta_check.R <input.csv: grouping,set,cohort,R_in,NR_in,R_out,NR_out> <output.csv>
# add = 0.5, to = "only0" reproduces the Woolf rule of main.py (0.5 to every cell of a table with a zero cell).
suppressPackageStartupMessages(library(metafor))
args <- commandArgs(trailingOnly = TRUE)
d <- read.csv(args[1], stringsAsFactors = FALSE)
# per (grouping, set) block g of 2 x 2 tables: log OR per cohort with escalc (0.5 added to every cell of a table with a zero cell),
# DL random-effects fit with rma; returns one row (grouping, set, k, pooled_log, tau2), NA when rma fails
res <- do.call(rbind, lapply(split(d, list(d$grouping, d$set), drop = TRUE), function(g) {
  es <- escalc(measure = "OR", ai = g$R_in, bi = g$NR_in, ci = g$R_out, di = g$NR_out, add = 0.5, to = "only0")
  # on an rma error (e.g. k = 1 or degenerate tables): return NULL so the row carries NA
  fit <- tryCatch(rma(yi, vi, data = es, method = "DL"), error = function(e) NULL)
  data.frame(grouping = g$grouping[1], set = g$set[1], k = nrow(g), pooled_log = if (is.null(fit)) NA else as.numeric(fit$b), tau2 = if (is.null(fit)) NA else fit$tau2)
}))
write.csv(res, args[2], row.names = FALSE)
cat(sprintf("metafor cross-check: %d meta-analyses\n", nrow(res)))

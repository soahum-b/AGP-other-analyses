#!/usr/bin/env Rscript
# Cohort comparison step 5 - R helper: export the parameters of the saved enzyme DMM fits so that main.py can compute the
# Dirichlet-multinomial posterior of new samples in Python (no refit; nothing but readRDS / fitted / mixturewt is called).
#   Rscript export_dmm_params.R <dmm_fits_all_K.rds> <K1,K2,..> <out_alpha.csv> <out_pi.csv>
# out_alpha.csv: K, component (EM<j>), feature (EC), alpha (Dirichlet parameter of the component)      [fitted(fit)]
# out_pi.csv:    K, component, pi (mixture weight), theta (sum of the component's alphas)              [mixturewt(fit)]
suppressPackageStartupMessages(library(DirichletMultinomial))
args <- commandArgs(trailingOnly = TRUE)
if (length(args) != 4) stop("usage: export_dmm_params.R fits.rds K1,K2,.. out_alpha.csv out_pi.csv")
fits <- readRDS(args[1]); Ks <- as.integer(strsplit(args[2], ",")[[1]])
alpha_rows <- list(); pi_rows <- list()
for (K in Ks) {
  if (K > length(fits)) stop(sprintf("K = %d not in the fits (length %d)", K, length(fits)))
  f <- fits[[K]]; a <- fitted(f)                                   # features x K
  stopifnot(ncol(a) == K)
  w <- mixturewt(f)
  for (j in seq_len(K)) {
    alpha_rows[[length(alpha_rows) + 1]] <- data.frame(K = K, component = paste0("EM", j), feature = rownames(a), alpha = a[, j], stringsAsFactors = FALSE)
    pi_rows[[length(pi_rows) + 1]] <- data.frame(K = K, component = paste0("EM", j), pi = w$pi[j], theta = w$theta[j])
  }
  cat(sprintf("K = %d: %d features, pi = %s\n", K, nrow(a), paste(sprintf("%.4f", w$pi), collapse = "/")))
}
write.csv(do.call(rbind, alpha_rows), args[3], row.names = FALSE)
write.csv(do.call(rbind, pi_rows), args[4], row.names = FALSE)

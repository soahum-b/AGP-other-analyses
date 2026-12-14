#!/usr/bin/env Rscript
# Cohort comparison step 1 - R side. Called by main.py; nothing is refit.
#   Rscript assign.R predict <work_dir> <ref> <dmm_fits_all_K.rds> <K1,K2,..> <target_depth> <cohort1,cohort2,..> <assignments_all_K.csv>
#       for every K: posterior membership of each cohort sample under the saved AGP fit (DirichletMultinomial::predict =
#       Dirichlet-multinomial evidence per component x saved mixture weight, normalised), on counts rescaled to <target_depth>
#       (proportions x depth, rounded) and on the native counts; AGP's own shares from mixture(fit), cross-checked
#       against the step-25 assignments_all_K.csv.
#   Rscript assign.R tumap <work_dir> <ref> <tumap_model.uwot> <genus_ppm.csv> <cohort1,..>
#       log2(ppm + 1) on the feature order of genus_ppm.csv -> uwot::umap_transform onto the saved step-26 model.
suppressPackageStartupMessages({ library(DirichletMultinomial); library(uwot) })
args <- commandArgs(trailingOnly = TRUE)
mode <- args[1]; work <- args[2]; ref <- args[3]

# read_counts(cohort, ref): the step-1 count matrix counts_<cohort>_<ref>.csv (written by main.py under work/) as a
# samples x features numeric matrix, row names = sample ids.
read_counts <- function(cohort, ref) {
  C <- read.csv(file.path(work, sprintf("counts_%s_%s.csv", cohort, ref)), row.names = 1, check.names = FALSE)
  as.matrix(C)
}

if (mode == "predict") {
  fits <- readRDS(args[4]); Ks <- as.integer(strsplit(args[5], ",")[[1]]); depth <- as.numeric(args[6])
  cohorts <- strsplit(args[7], ",")[[1]]
  agp_assign <- read.csv(args[8], check.names = FALSE, stringsAsFactors = FALSE)
  shares <- list()
  for (K in Ks) {
    f <- fits[[K]]
    stopifnot(ncol(fitted(f)) == K)
    feats <- rownames(fitted(f))
    # AGP shares from the saved fit's own posteriors
    post <- mixture(f); cl <- paste0("MT", apply(post, 1, which.max))
    ref_lab <- agp_assign[[paste0("K", K)]]
    if (!is.null(rownames(post)) && all(rownames(post) %in% agp_assign$sample_name)) {
      ref_lab <- agp_assign[[paste0("K", K)]][match(rownames(post), agp_assign$sample_name)]
    } else if (length(ref_lab) != length(cl)) stop("assignments_all_K.csv and the fit differ in sample number")
    agree <- mean(cl == ref_lab)
    tab <- table(factor(cl, levels = paste0("MT", seq_len(K))))
    # expected proportions of each component (Dirichlet parameters normalised) for the nearest-centroid check of main.py
    alpha <- fitted(f); expected <- sweep(alpha, 2, colSums(alpha), "/"); colnames(expected) <- paste0("MT", seq_len(K))
    write.csv(data.frame(feature = rownames(expected), expected, check.names = FALSE), file.path(work, sprintf("centroids_%s_K%d.csv", ref, K)), row.names = FALSE)
    shares[[length(shares) + 1]] <- data.frame(reference = ref, K = K, component = names(tab), n = as.integer(tab), share = as.numeric(tab) / sum(tab),
                                               agreement_with_assignments_all_K = agree, pi = mixturewt(f)$pi, theta = mixturewt(f)$theta)
    cat(sprintf("[%s] K=%d: AGP argmax vs assignments_all_K agreement %.4f; sizes %s\n", ref, K, agree, paste(tab, collapse = "/")))
    for (co in cohorts) {
      C <- read_counts(co, ref)
      if (!setequal(colnames(C), feats)) stop(sprintf("%s/%s: feature set differs from the fit (%d vs %d; missing %s)", co, ref, ncol(C), length(feats), paste(head(setdiff(feats, colnames(C))), collapse = ";")))
      C <- C[, feats, drop = FALSE]
      native <- C; storage.mode(native) <- "integer"
      if (any(is.na(native))) { storage.mode(native) <- "double" }    # counts beyond .Machine$integer.max: keep double, lgamma is fine
      prop <- C / rowSums(C)
      resc <- round(prop * depth)
      for (sc in c("rescaled", "native")) {
        X <- if (sc == "rescaled") resc else native
        P <- predict(f, X)
        colnames(P) <- paste0("MT", seq_len(K)); rownames(P) <- rownames(C)
        write.csv(data.frame(sample_id = rownames(P), P, check.names = FALSE), file.path(work, sprintf("posterior_%s_%s_K%d_%s.csv", co, ref, K, sc)), row.names = FALSE)
      }
      # negative log evidence per component (rescaled counts; no mixture weight) - the UPF-pole score of main.py is a difference of two columns
      NLE <- predict(f, resc, logevidence = TRUE)
      colnames(NLE) <- paste0("MT", seq_len(K)); rownames(NLE) <- rownames(C)
      write.csv(data.frame(sample_id = rownames(NLE), NLE, check.names = FALSE), file.path(work, sprintf("nle_%s_%s_K%d_rescaled.csv", co, ref, K)), row.names = FALSE)
      # multinomial re-draws at the AGP depth: modal component over N_DRAW draws and its stability (share of draws agreeing with the mode)
      N_DRAW <- 25; set.seed(20261214 + K)
      # one multinomial re-draw d: resample every sample's counts at the AGP depth from its proportions and return the
      # argmax component of predict() for each sample (a vector of length n samples)
      draws <- sapply(seq_len(N_DRAW), function(d) {
        # per sample p (a row of proportions): one multinomial draw of `depth` reads
        Xd <- t(apply(prop, 1, function(p) rmultinom(1, depth, p)))
        apply(predict(f, Xd), 1, which.max)
      })
      # per sample v (its N_DRAW argmax components): the modal component as an integer
      modal <- apply(draws, 1, function(v) as.integer(names(which.max(table(v)))))
      # per sample i: share of the N_DRAW draws that agree with its modal component (stability)
      stab <- sapply(seq_len(nrow(draws)), function(i) mean(draws[i, ] == modal[i]))
      write.csv(data.frame(sample_id = rownames(C), modal = paste0("MT", modal), stability = stab, n_draws = N_DRAW), file.path(work, sprintf("multinomial_%s_%s_K%d.csv", co, ref, K)), row.names = FALSE)
      cat(sprintf("  %s: n=%d; rescaled argmax sizes %s\n", co, nrow(C), paste(table(factor(apply(read.csv(file.path(work, sprintf("posterior_%s_%s_K%d_rescaled.csv", co, ref, K)), row.names = 1), 1, which.max), levels = seq_len(K))), collapse = "/")))
    }
  }
  write.csv(do.call(rbind, shares), file.path(work, sprintf("agp_shares_%s.csv", ref)), row.names = FALSE)
} else if (mode == "tumap") {
  model <- uwot::load_uwot(args[4]); feats <- names(read.csv(args[5], nrows = 1, check.names = FALSE))[-1]
  cohorts <- strsplit(args[6], ",")[[1]]
  cat(sprintf("uwot model: %d features, %d training samples; genus_ppm.csv has %d features\n", model$metric$euclidean$ndim %||% NA, nrow(model$embedding), length(feats)))
  for (co in cohorts) {
    C <- read_counts(co, ref)
    if (!setequal(colnames(C), feats)) stop(sprintf("%s: feature set differs from genus_ppm.csv", co))
    C <- C[, feats, drop = FALSE]
    L2 <- log2(C / rowSums(C) * 1e6 + 1)
    set.seed(2138)
    emb <- uwot::umap_transform(L2, model, n_threads = 4)
    write.csv(data.frame(sample_id = rownames(C), tumap1 = emb[, 1], tumap2 = emb[, 2]), file.path(work, sprintf("tumap_%s.csv", co)), row.names = FALSE)
    cat(sprintf("  %s: %d samples projected; tumap1 range %.2f..%.2f\n", co, nrow(emb), min(emb[, 1]), max(emb[, 1])))
  }
} else stop("mode must be predict or tumap")

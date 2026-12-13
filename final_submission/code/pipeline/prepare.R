# Run from the repository root. Extract only the dataset from the pinned CRAN archive.
version <- "1.0.2"
archive <- file.path("data/raw", paste0("prodest_", version, ".tar.gz"))
source_url <- paste0("https://cran.r-project.org/src/contrib/", basename(archive))
archive_hash <- "baa28cad858a869e481fb4f7c43ed3902a944143d1c236282386f54e7974527b"
dir.create(dirname(archive), recursive = TRUE, showWarnings = FALSE)
if (!file.exists(archive)) {
  staged <- tempfile(fileext = ".tar.gz")
  download.file(source_url, staged, mode = "wb")
  stopifnot(unname(tools::sha256sum(staged)) == archive_hash, file.copy(staged, archive))
  unlink(staged)
}
stopifnot(unname(tools::sha256sum(archive)) == archive_hash)
extraction <- tempfile("chilean-")
dir.create(extraction)
member <- "prodest/data/chilean.rda"
untar(archive, files = member, exdir = extraction)
bundle <- new.env(parent = emptyenv())
stopifnot(identical(load(file.path(extraction, member), envir = bundle), "chilean"))
unlink(extraction, recursive = TRUE)
raw <- bundle$chilean
stopifnot(identical(names(raw), c("Y", "sX", "fX1", "fX2", "pX", "inv", "idvar", "timevar")),
          !anyNA(raw[c("idvar", "timevar")]),
          !anyDuplicated(raw[c("idvar", "timevar")]))
lag_row <- match(paste(raw$idvar, raw$timevar - 1), paste(raw$idvar, raw$timevar))
# Source fields are documented as natural logs. Sum labour on the original scale.
largest <- pmax(raw$fX1, raw$fX2)
panel <- data.frame(
  firm = raw$idvar, year = raw$timevar, log_value_added = raw$Y,
  log_capital = raw$sX,
  log_skilled_labor = raw$fX1, log_unskilled_labor = raw$fX2,
  log_labor = largest + log(exp(raw$fX1 - largest) + exp(raw$fX2 - largest)),
  skilled_share = plogis(raw$fX1 - raw$fX2),
  lag_log_investment = raw$inv[lag_row],
  lag_log_value_added = raw$Y[lag_row]
)
eligible <- apply(is.finite(as.matrix(panel)), 1, all)
audit <- data.frame(firm = panel$firm, year = panel$year,
                    has_prior_year = !is.na(lag_row), eligible = eligible)
sample <- panel[eligible, ]
sample <- sample[order(sample$firm, sample$year), ]
dir.create("data/processed", recursive = TRUE, showWarnings = FALSE)
dir.create("data/metadata", recursive = TRUE, showWarnings = FALSE)
write.csv(sample, "data/processed/chilean_firms.csv", row.names = FALSE)
write.csv(audit, "data/metadata/eligibility.csv", row.names = FALSE)
write.csv(data.frame(package = "prodest", version = version, url = source_url,
                     sha256 = archive_hash, source_rows = nrow(raw),
                     source_firms = length(unique(raw$idvar)),
                     eligible_rows = nrow(sample), eligible_firms = length(unique(sample$firm))),
          "data/metadata/provenance.csv", row.names = FALSE)
cat(sprintf("Prepared %d firm-years from %d firms.\n", nrow(sample), length(unique(sample$firm))))

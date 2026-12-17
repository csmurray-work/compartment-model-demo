# Read the printed transfer parameters with the original decimal precision.
rates <- read.csv("rates.csv", colClasses = "character")
stopifnot(nrow(rates) == 8, !anyDuplicated(rates$parameter))
for (condition in c("physiological", "high_rate")) {
    transfer <- matrix(0, 4, 4)
    for (k in seq_len(nrow(rates))) {
        i <- as.integer(substr(rates$parameter[k], 2, 2))
        j <- as.integer(substr(rates$parameter[k], 3, 3))
        transfer[j, i] <- as.numeric(rates[[condition]][k])
    }
    stopifnot(all(is.finite(transfer)), all(transfer >= 0))
    diag(transfer) <- -colSums(transfer)
    stopifnot(max(abs(colSums(transfer))) < 1e-12)
    print(condition)
    print(transfer)
}

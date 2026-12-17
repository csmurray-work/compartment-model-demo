# Run after python model.py. Values are amounts in arbitrary units.
x <- read.csv("trajectory.csv")
states <- as.matrix(x[c("central", "tissue_a", "tissue_b", "tissue_c")])
stopifnot(nrow(x) > 1, all(is.finite(x$time)), all(diff(x$time) > 0),
          all(is.finite(states)), min(states) >= -1e-9)
total <- rowSums(states)
stopifnot(abs(total[1] - 1) < 1e-8, all(diff(total) <= 1e-8))

# Integrate each interval using its actual width, including uneven grids.
dt <- diff(x$time)
area <- apply(states, 2, function(y) {
    sum(dt * (y[-length(y)] + y[-1]) / 2)
})
peak_time <- x$time[apply(states, 2, which.max)]
print(data.frame(peak_time, area))

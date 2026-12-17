"""Compare two equal-size schedules and omit each interior visit in turn."""
import numpy as np

from model import LABELS, example

SCHEDULES = {
    "uniform": (0, 4, 8, 12, 16, 20, 24),
    "early": (0, 0.5, 1, 2.5, 6, 12, 24),
}


def area(times, y):
    """Integrate each amount column on an increasing, possibly uneven grid."""
    if len(times) != len(y) or len(times) < 2 or np.any(np.diff(times) <= 0):
        raise ValueError("Provide observations on an increasing grid")
    return (np.diff(times) @ ((y[1:] + y[:-1]) / 2))


def compare():
    times, y = example()
    reference = area(times, y)
    for name, visits in SCHEDULES.items():
        indices = np.searchsorted(times, visits)
        if not np.array_equal(times[indices], visits):
            raise ValueError("Visits must be on the reference grid")

        def percent_error(idx):
            return 100 * (area(times[idx], y[idx]) / reference - 1)

        full = percent_error(indices)
        errors = np.array([percent_error(np.delete(indices, k))
                           for k in range(1, len(visits) - 1)])
        for j, label in enumerate(LABELS):
            k = np.argmax(abs(errors[:, j]))
            yield name, label, full[j], visits[k + 1], errors[k, j]


if __name__ == "__main__":
    print("schedule,compartment,error_pct,worst_omitted_time,error_after_omission_pct")
    for name, label, err, visit, omitted in compare():
        print(f"{name},{label},{err:.2f},{visit},{omitted:.2f}")

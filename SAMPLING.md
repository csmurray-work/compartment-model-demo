# Seven observations, two sampling schedules

I wanted to see how much of the apparent exposure difference could come from the timing of measurements alone. I sampled the same four simulated curves on two schedules with seven observations each.

- **Uniform** uses times 0, 4, 8, 12, 16, 20 and 24.
- **Early** uses times 0, 0.5, 1, 2.5, 6, 12 and 24.

Run `python sampling.py` after installing the model dependencies. To save the results, redirect output to a CSV file. The script calls the existing model and requires no external records.

## Analysis

I used the trapezoidal area under the amount curve from time 0 to 24. Each percentage is 100 × (sampled area / reference area − 1). The reference uses all 97 simulated observations, spaced 0.25 units apart. Positive values indicate overestimation relative to this numerical reference.

| Compartment | Uniform | Early | Most consequential missed time on early schedule | Early error after omission |
|---|---:|---:|---:|---:|
| Central | +42.45% | +4.95% | 2.5 | +19.47% |
| Tissue A | −9.72% | +1.02% | 12 | +6.07% |
| Tissue B | −6.61% | −0.41% | 2.5 | −2.78% |
| Tissue C | −5.25% | −1.18% | 12 | −3.44% |

For the missed-visit analysis I dropped each interior observation in turn and retained the largest absolute error per compartment. I kept both endpoints fixed so the integration window stayed constant.

The uniform schedule bridges the steep initial central decline with one long straight line. Moving observations earlier reduced that error. But dropping the measurement at 12 leaves an 18-unit gap for the early schedule, which matters for tissues A and C.

The model uses synthetic amounts. Concentration-based exposure would require compartment volumes. This exercise measures numerical sensitivity to sampling and does not estimate clinical effects or identify an optimal patient schedule.

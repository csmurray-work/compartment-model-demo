# Four-compartment transport model

How can the amount in a peripheral compartment rise while the total amount falls? This Python example follows one unit of material as it moves between a central compartment and three peripheral compartments. Each compartment also loses material through first-order elimination.

![Four simulated amounts and their declining total over 24 time units](trajectory.png)

The simulated system retains about **39.3%** of its starting amount at time 24. The dashed line tracks the sum across compartments. Transfers redistribute material, while elimination decreases that sum.

## [How much does the sampling schedule matter?](SAMPLING.md)

Moving seven observations earlier reduced central area error from 42.45% to 4.95% in this simulation.

## Reproduce the simulation

Tested with Python 3.12. In a virtual environment, run

```sh
python -m pip install -r requirements.txt
python model.py
python -m unittest discover -v
python -m pip install matplotlib==3.10.8
python plot.py
```

The model writes 97 time points to `trajectory.csv`. Only the optional figure requires Matplotlib.

## Check the output with R

After running `python model.py`, run `Rscript check.R` in the same directory. The [base R script](check.R) checks the time grid, nonnegative amounts, initial total and monotone loss. It estimates the area under each amount curve using trapezoids.

| Compartment | Sampled peak time | Area (amount × time) |
|---|---:|---:|
| Central | 0 | 2.4712 |
| Tissue A | 2.5 | 5.0751 |
| Tissue B | 4 | 4.6570 |
| Tissue C | 7 | 2.9764 |

Tissue C peaks last even as the total declines. Peak times refer to the sampled grid. The script checks the exported trajectory produced by Python and does not refit the model.

## Method

The column vector of amounts obeys **dx/dt = A x**. For a transfer from compartment j to i, add the rate to A[i,j] and subtract it from A[j,j]. Subtract each elimination rate from its diagonal entry. SciPy computes the matrix exponential at each sampling time. The tests check conservation without elimination, exponential decay, monotone total loss and invalid rates.

This AI-assisted educational example uses synthetic rate constants and arbitrary units. It illustrates a method from my pharmacokinetic modeling interests. It contains no patient measurements or fitted drug parameters. Converting amounts to concentrations would require compartment volumes.

## Research context

The [Parkinson’s disease thesis](https://github.com/csmurray-work/parkinsons-thesis) explains how compartmental transport relates to cellular modeling. This example isolates transfer and elimination with illustrative parameters. See the thesis repository for a separate check on simulation timestamps.

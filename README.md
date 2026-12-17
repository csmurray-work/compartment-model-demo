# Four-compartment transport | Checking an amount model

I use this project to explore a question from my graduate work in pharmacokinetic modeling. How can the amount in a tissue rise while the total amount in the system falls?

A single input starts in the central compartment. Three peripheral compartments exchange material with it. Each transfer subtracts from one compartment and adds to another, so those terms cancel when I sum the equations. Elimination can still reduce the total.

## How I check the calculation

- **Mass balance.** I set elimination to zero and check that the total stays constant.
- **Numerical agreement.** I compare the matrix exponential solution of `dx/dt = A x` with an independent solver at uneven times.
- **Sampling.** I hold the simulated trajectory fixed and change which observations enter the area calculation. [Sampling notes](SAMPLING.md)
- **Independent review.** I use [base R](check.R) to check the exported time grid, nonnegative amounts and total loss, then summarize sampled peaks and areas.

## Reproduce the checks

In a Python virtual environment, run

```sh
python -m pip install -r requirements.txt
python -m unittest discover -v
python model.py
python sampling.py
```

If R is installed, run `Rscript check.R` after generating the local CSV.

I use illustrative rates and amounts here. A concentration calculation would also require compartment volumes. The [thesis companion](https://github.com/csmurray-work/parkinsons-thesis) explains the anatomical model and the [source notes](PROVENANCE.md) describe the scope of this exercise.

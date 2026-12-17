# Four-compartment transport | Research context and software verification

Christopher Murray explored compartmental pharmacokinetic modeling in his Rutgers graduate research on Parkinson’s disease. This separate, AI-assisted educational implementation illustrates transfer and elimination in a generic system. It is not the thesis model, a reconstruction of measured concentrations, or fitted pharmacokinetics. See [research context](https://github.com/csmurray-work/parkinsons-thesis) and the [source manifest](PROVENANCE.md).

## What the software checks

The implementation evaluates a linear amount model, `dx/dt = A x`, after an initial bolus. A transfer from compartment j to i adds a rate to matrix entry A[i,j] and subtracts it from A[j,j]; elimination reduces the diagonal. Transfers cancel when the amounts are summed. An independent numerical solver provides a check of the matrix-exponential implementation at uneven sample times. This verifies the illustrative solver, not the historical thesis topology or parameters.

## Run the checks

In a Python virtual environment:

```sh
python -m pip install -r requirements.txt
python -m unittest discover -v
```

For developer diagnostics, `python model.py` writes a local synthetic CSV. The optional `Rscript check.R` checks that export and requires R. [Sampling checks](SAMPLING.md) explain how to inspect the synthetic diagnostic without putting generated trajectories, estimates, or pictures alongside the research description.

# Four-compartment transport | Research context and software verification

I explored compartmental pharmacokinetic modeling in my Rutgers graduate research on Parkinson’s disease. I use this separate, AI-assisted example to explain transfer and elimination in a generic system. It is not the thesis model, a reconstruction of measured concentrations, or fitted pharmacokinetics. See [research context](https://github.com/csmurray-work/parkinsons-thesis) and the [source manifest](PROVENANCE.md).

## Comparing the two model structures

The [historical model](https://github.com/csmurray16/metabolicpd-Toph/blob/2b4a52f8ff0e4427ca9e811cc23eb9b2fbc3ba11/compartmentalized_pb_pk_model.py) includes direct brain–CSF exchange and an input into blood over time. This example connects three peripheral compartments to one central compartment and starts with a single bolus. I use it to check conservation and elimination independently. Matching the number of compartments does not make the trajectories interchangeable.

I reviewed the original plot legends, units and sampling grid in a separate [source audit](https://github.com/csmurray-work/pk-model-audit).

## What I verify in the example

The implementation evaluates a linear amount model, `dx/dt = A x`, after an initial bolus. A transfer from compartment j to i adds a rate to matrix entry A[i,j] and subtracts it from A[j,j]; elimination reduces the diagonal. I check that the transfers cancel when I sum the amounts. An independent numerical solver provides a check of the matrix-exponential implementation at uneven sample times. This verifies the illustrative solver, not the historical thesis topology or parameters.

## Run the checks

In a Python virtual environment:

```sh
python -m pip install -r requirements.txt
python -m unittest discover -v
```

For developer diagnostics, `python model.py` writes a local synthetic CSV. The optional `Rscript check.R` checks that export and requires R. [Sampling checks](SAMPLING.md) explain how to inspect the synthetic diagnostic without putting generated trajectories, estimates, or pictures alongside the research description.

# Parkinson’s Disease Pharmacokinetics — A Four-Compartment Model in Python

[Python model](reconstructed_pk.py) · [Original scripts](original/) · [Project index](https://github.com/csmurray-work/Projects)

**How much of a drug reaches the brain when transport rates change?** For my master’s research on Parkinson’s disease, I modeled how a drug moves between blood, brain, cerebrospinal fluid (CSF) and peripheral tissues.

I started with a four-compartment model and worked through the transfer rates, elimination terms, and drug input. I've kept my original 2023 Python scripts in [`original/`](original/) alongside a more structured [reconstruction](reconstructed_pk.py). The reconstruction makes it easier to run simulations and check the underlying mathematics without losing the earlier work.

## Exploring the model

The four compartments exchange drug through directed pathways. The model uses two sets of illustrative transfer rates, which I called *physiological* and *high rate* in my working scripts. These are model assumptions, not fitted measurements from patients.

To run the reconstruction:

```bash
python -m pip install numpy scipy pytest
python reconstructed_pk.py
pytest -q
```

The [reconstruction notes](RECONSTRUCTION.md) explain what changed from the archival implementation, while [`validation/`](validation/) contains the earlier comparison between my thesis table and working parameter vectors.

## What I'm still working through

The original scripts and the thesis do not agree on every parameter. I also found a plot-label reversal in the earlier coupling script, and the scripts refer to concentrations even though the state equations track amounts. I would rather leave those questions visible than make the results appear more certain than they are.

The next goal is to connect the simulated brain exposure to the lower-level biochemical model. That connection still needs defensible coupling equations and compatible units; the current repository is a working PK reconstruction, not a completed multiscale simulation.

## Research background and collaboration

I developed this compartmental work as part of my thesis, *Integrative Modeling of Macroscopic and Microscopic Pathophysiology in Parkinson's Disease* (Rutgers University–Camden, 2024; ProQuest 31241976). My broader Parkinson's research involved collaboration with [Chris Denaro](https://github.com/chrisDev-2B), including work on protein interactions and biochemical network modeling. The related `metabolicpd` package credits Logan Reed; I preserve that attribution rather than presenting shared software as entirely my own.

For the bigger research picture, see my [thesis repository](https://github.com/csmurray-work/parkinsons-thesis) and [protein-network work](https://github.com/csmurray-work/PD-WPPINA).

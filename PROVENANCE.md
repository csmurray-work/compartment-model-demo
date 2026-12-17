# Source manifest and publication status

| Material | Provenance | Status |
| --- | --- | --- |
| Research context | Christopher Murray’s graduate study of Parkinson’s disease and compartmental transport; [thesis context](https://github.com/csmurray-work/parkinsons-thesis), [historical academic repository](https://github.com/csmurray16/metabolicpd-Toph) | Context links only; neither is permission to copy historical code, figures, or datasets |
| `model.py`, `test_model.py`, `sampling.py`, `check.R`, `plot.py` | Standalone AI-assisted educational code with illustrative, arbitrary rate constants and nominal starting amounts | Synthetic verification only; not thesis parameters or a patient dataset |
| `trajectory.csv`, `trajectory.png` | Local outputs when diagnostics are run | Not repository evidence; both ignored on the default branch |

This demo uses central and generic peripheral compartments, a bidirectional hub-and-spoke topology, first-order rates with units of inverse nominal time, and an initial bolus, not a continuing input. A concentration would require an explicit compartment volume. The historical work uses named anatomical compartments and includes dose events; the generic model has neither anatomical equivalence nor a time-varying dose schedule. Resolve any historical amount-versus-concentration ambiguities against the primary equations before reusing the parameters. No source study, units calibration, fitted parameter set, copied thesis data, or original thesis figure is supplied. Before claiming a match to the thesis, verify the primary equations, input convention, units, topology, and publication permission. Use exact cleared materials with recorded hashes where applicable rather than reconstructed stand-ins.

The earlier generated figure remains in Git history by design; it was removed from the current branch and no history was rewritten.

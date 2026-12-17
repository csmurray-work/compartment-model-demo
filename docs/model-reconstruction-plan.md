# Reconstructing the original four-compartment PK model

This project should be based on the original research scripts, not a synthetic substitute. Source candidates in the earlier thesis archive include `compartmentalized_pb_pk_model.py` and `pb_pk model to lower-level model.py`; authorship marker `19735` was confirmed by the account owner as Christopher Murray.

Compartments: brain (x1), CSF (x2), blood (x3), peripheral tissue (x4). Directed transfer parameters a_ij, elimination E1..E4, and blood drug input D are described in the thesis. The editable diagram `Compartmentalized Model (Blood, Brain, CSF, PT) w_ description.drawio` is an additional cross-check.

## Acceptance criteria
- Compare original ODEs with code line by line.
- Check units, positivity, mass balance and zero-input behavior.
- Supply a documented example using explicitly labeled illustrative parameters unless experimental estimates are verified.
- Add deterministic tests and a reproducible execution command.
- Credit external libraries and scientific references.

Do not claim that reconstruction or testing is complete until the actual source scripts have been incorporated and run.

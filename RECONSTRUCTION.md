# Four-compartment PK reconstruction

This repository now includes my original 2023 compartment PK scripts and a separately labeled reconstruction. The archive used the author identifier `19735`, which I identify as Christopher Murray. The broader metabolicpd package in the source ZIP credits Logan Reed and is not represented as my sole work.

## Run the reconstruction
```bash
python -m pip install numpy scipy pytest
python reconstructed_pk.py
pytest -q
```

`reconstructed_pk.py` solves a four-state **amount** model using piecewise-constant blood infusion windows, with physiological and high-rate parameter vectors transcribed from my original solver. The original code in `original/` is preserved without modification. `validation/` holds the earlier Table 3.1 comparison.

### Verified locally
Five tests passed: internal mass conservation, elimination accounting, nonnegative simulated states, no-dose/no-elimination conservation, and interpolation. These checks are not clinical validation.

### Open scientific questions
- The original solver plots concentration units despite describing states as drug amounts; compartment volumes are not supplied.
- The original lower-level script reverses physiological/high-rate labels in plots.
- Seven of sixteen original script rate values differ from thesis Table 3.1.
- The original script's discontinuous dosing and sampling strategy differs from the segmented solver here.
- The LIFE metabolic network has **not** been coupled to this PK reconstruction. The `metabolicpd` library, simulation scripts, and biological matrices need a separate provenance and integration review.

No clinical parameter estimation or reproduction of the thesis figure is claimed.

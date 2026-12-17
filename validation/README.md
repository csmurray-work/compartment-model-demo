# Thesis parameter comparison (archival)

This folder consolidates the earlier `pk-model-audit` work into the compartment-model project. It is **not** a separate pharmacokinetic model, and its CSV does not represent measured patient outcomes.

- `audit.py` parses the original archival Python solver script's literal `A` and `A1` vectors without executing it.
- `comparison.csv` records the previously reported comparisons against thesis Table 3.1; seven of sixteen parameters were marked different.
- The original script is not present here, so this result cannot currently be reproduced from this repository alone.

From the repository root, once the verified original script is available locally:

```sh
python validation/audit.py /path/to/compartmentalized_pb_pk_model.py rates.csv > /tmp/parameter-comparison.csv
diff -u validation/comparison.csv /tmp/parameter-comparison.csv
```

This is a historical consistency check, not a fitted PK analysis or a complete scientific validation. Resolve scenario labels and figure provenance before drawing biological conclusions. The original standalone audit repository should be made private, not deleted, until references and history are reviewed.

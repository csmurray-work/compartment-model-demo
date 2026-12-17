# Synthetic sampling diagnostic

Run `python sampling.py` after installing the model dependencies. The script compares trapezoidal area on two equally sized schedules against a denser synthetic reference, then checks which omitted interior visit changes the error most. Both endpoints are retained when testing omissions, so the integration window is fixed.

The CSV is a numerical diagnostic on arbitrary amounts, not evidence about patients, concentration exposure, or optimal clinical schedules. No simulated estimates or figures are presented as portfolio evidence. See [source manifest](PROVENANCE.md).

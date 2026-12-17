# Transport model sources and assumptions

I use the [research overview](https://github.com/csmurray-work/parkinsons-thesis) for biological context. The Python and R code here is an independent AI-assisted exercise in numerical verification.

| Component | Scope |
|---|---|
| Model | A central compartment exchanges material with three peripheral compartments. Rates are illustrative and expressed per nominal time unit. |
| Input | A single initial amount. The anatomical research question also involved timed inputs and direct exchange between brain and cerebrospinal fluid. |
| Measurements | The state tracks amounts. No compartment volumes or observed concentrations are supplied. |
| Local output | Running the scripts produces synthetic diagnostics. The CSV and plot are excluded from the current branch. |

The software checks test numerical behavior. Reproducing a thesis figure would require its exact equations, input schedule, parameters, initial state, unit definitions and source records. No fitted parameters or collaborative source files are distributed here.

# Four-compartment transport | Thesis Tables 3.1 and 3.2

I use the transfer rates printed in my thesis to construct the internal transfer matrix for brain, cerebrospinal fluid (CSF), blood and peripheral tissues (PT). Both columns in [rates.csv](rates.csv) preserve the decimal values in Table 3.1.

| Parameter | Direction | Physiological | High rate |
|---|---|---:|---:|
| a12 | Brain → CSF | 1 | 1 |
| a13 | Brain → Blood | 0.0001 | 0.0005 |
| a21 | CSF → Brain | 0.8 | 0.8 |
| a23 | CSF → Blood | 0.05 | 0.08 |
| a31 | Blood → Brain | 0.001 | 0.005 |
| a32 | Blood → CSF | 0.0002 | 0.001 |
| a34 | Blood → PT | 0.5 | 0.75 |
| a43 | PT → Blood | 0.5 | 0.75 |

## Reproduce the matrix

Run `python model.py` with Python 3.10+ or `Rscript check.R` with base R. The column is the origin and the row is the destination. Each transfer appears once as a loss and once as a gain. The columns therefore sum to zero before excretion and external inputs.

## What I can verify

The thesis describes an initial value of 1 in blood and 0 in the other compartments. The rates are model assumptions. I do not interpret them as fitted participant data.

Equation 3.2 in my annotated manuscript includes D in the blood and PT equations. The implementation I reviewed adds D to blood only. The rate table also omits numerical excretion rates. I leave those terms unresolved and report only the transfer matrix. I have not regenerated Figure 3.9.

[Parameter comparison](https://github.com/csmurray-work/pk-model-audit) · [Thesis overview](https://github.com/csmurray-work/parkinsons-thesis)

Source — Christopher Murray, *Integrative Modeling of Macroscopic and Microscopic Pathophysiology in Parkinson’s Disease*, Rutgers University–Camden, 2024. Annotated manuscript, pp. 20 and 28–30. ProQuest 31241976.

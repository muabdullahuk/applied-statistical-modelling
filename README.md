# Sampling uncertainty across two datasets

Two contrasts illustrate how much uncertainty a point estimate can hide. Each interval uses 5,000 within-group bootstrap resamples with a fixed seed of 42.

| Mean difference | Group sizes | Estimate | 95% percentile interval |
|---|---|---:|---:|
| Gentoo minus Adelie body mass (g) | 61 / 73 | 1,441.34 | 1,331.14 to 1,550.11 |
| Goalkeeper minus centre-back age (years) | 143 / 362 | 0.72 | −0.25 to 1.73 |

The player interval includes zero. The data do not resolve even the direction of that age difference with much precision. Both analyses exclude missing outcomes. Resampling assumes independent observations within groups and does not adjust for selection, club clustering or covariates.

## Data contract

The modified penguin CSV uses species and body_mass_g. The football workbook uses Age and Position 1 (GK or CB). The code reads the first sheet and never emits individual names.

## Run locally

Use Python 3.12 in a fresh virtual environment from the repository root.

```bash
python -m pip install -r requirements.txt
python -m unittest -v
python study.py /path/to/penguins_size_modified.csv /path/to/football_players_FIFA_simplified.xlsx
```

## Provenance and scope

New Python analysis of two datasets used in a group statistics assignment. The workflow was developed with AI assistance. The group report, teammate-authored R analysis and underlying records are excluded.

"""Illustrate sampling uncertainty for a difference of group means."""
import sys
import json
import numpy as np
import pandas as pd


def contrast(a, b, draws=5000):
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    if any(x.ndim != 1 or not np.isfinite(x).all() for x in (a, b)):
        raise ValueError("Expected finite one-dimensional samples")
    if min(len(a),len(b)) < 2:
        raise ValueError('Need two or more observations per group')
    rng = np.random.default_rng(42)
    def bootstrap(x):
        return rng.choice(x, size=(draws,len(x)),replace=True).mean(axis=1)
    dist = bootstrap(a)-bootstrap(b)
    return dict(n=[len(a),len(b)], difference=round(float(np.mean(a)-np.mean(b)),2),
                percentile_95=np.quantile(dist,[.025,.975]).round(2).tolist())


if __name__ == '__main__':
    penguins = pd.read_csv(sys.argv[1])
    players = pd.read_excel(sys.argv[2])
    def groups(df,col,target,a,b):
        return contrast(*[df.loc[df[col].eq(group),target].dropna().to_numpy() for group in (a,b)])
    print(json.dumps(dict(gentoo_minus_adelie_grams=groups(penguins,'species','body_mass_g','Gentoo','Adelie'),
                          goalkeeper_minus_centre_back_years=groups(players,'Position 1','Age','GK','CB')),indent=2))

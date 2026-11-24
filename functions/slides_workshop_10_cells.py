# slides_workshop_10_cells.py ------------------------------------------------
# Python twin of the CHECK in slides_workshop_10_cells.R (not of the generator:
# R and numpy draw different random numbers, so the data come from the CSV).
# Reads the hypothetical capacitor life test (30 units in each of three ovens),
# fits a Weibull to each oven, then regresses ln(c) on the temperature factor
# TF = 1/(kT) to estimate the activation energy dH. Same numbers as R.
# Run from the top of the repo:
#   python -X utf8 -P functions/slides_workshop_10_cells.py
import sys
import numpy as np
import pandas as pd
sys.path.append("functions")
from functions_mle import get_mle

k = 1 / 11605
def tf(temp):
    return 1 / (k * (np.asarray(temp, dtype=float) + 273.15))

cells = pd.read_csv("workshops/capacitor_cells.csv")

def weibull_fit(d):
    out = get_mle(t=list(d["hours"]), dist="weibull").iloc[0]
    return pd.Series({"n": len(d), "m": out["m"], "c": out["c"], "loglik": out["loglik"]})

fits = cells.groupby("temp").apply(weibull_fit, include_groups=False).reset_index()
print(fits.to_string(index=False, float_format=lambda x: f"{x:.5g}"))

fits = fits.assign(tf=tf(fits["temp"]), ln_c=np.log(fits["c"]))
slope, intercept = np.polyfit(fits["tf"], fits["ln_c"], 1)
c_25 = float(np.exp(intercept + slope * tf(25)))
print("\nSlope (dH estimate):", round(float(slope), 3))
print("Predicted c at 25 C:", round(c_25), "hours")
print("AF 85/125:", round(fits["c"].iloc[0] / fits["c"].iloc[2], 1),
      " AF 105/125:", round(fits["c"].iloc[1] / fits["c"].iloc[2], 1))

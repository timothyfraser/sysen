# 10_workshop_arrhenius.py
# Tim Fraser
# From Failure Times to an Arrhenius Prediction, Stage by Stage
#
# This is the Python twin of 10_workshop_arrhenius.R, section by section.
# Thirty capacitors baked in each of three ovens (85, 105 and 125 degrees C)
# until they failed. We fit a Weibull to each oven, compare them with
# acceleration factors, fit the Arrhenius line through log(c) and the
# temperature factor, then predict life at a normal 25 degrees C.
# The data in workshops/capacitor_cells.csv is hypothetical.
# Run this file from the top of the project folder, section by section.


# 1. Packages and data ##############################################

# Load packages
import sys
import numpy as np
import pandas as pd
from scipy.stats import weibull_min
import matplotlib.pyplot as plt

# Load our helper functions
sys.path.append("functions")
from functions_mle import get_mle

# Load data: one row per capacitor, its oven temperature, and its hours to failure
d = pd.read_csv("workshops/capacitor_cells.csv")
print(d)


# 2. Fit the three ovens ############################################

# get_mle() takes a vector of failure times and finds the most likely Weibull.
# One call per oven: shape m and characteristic life c.
cells = d.groupby("temp")["hours"].apply(get_mle, dist = "weibull").droplevel(1).reset_index()

print(cells[["temp", "m", "c"]])


# 3. Acceleration factors ###########################################

# How many times longer does a cell last at each temperature than at 125 C?
c_125 = cells.loc[cells["temp"] == 125, "c"].iloc[0]
print(cells.assign(af_vs_125 = cells["c"] / c_125)[["temp", "c", "af_vs_125"]])


# 4. Arrhenius: fit the line ########################################

# Let's calculate temperature factor 'tf',
# so we only have to supply a temperature in Celsius
def tf(temp):
  k = 1 / 11605   # Get Boltzmann's constant
  return 1 / (k * (temp + 273.15)) # Get TF!

cells = cells.assign(tf = tf(cells["temp"]))

# The Arrhenius model is a straight line: log(c) = alpha + dH * tf
dh, alpha = np.polyfit(cells["tf"], np.log(cells["c"]), deg = 1)
# The slope on tf is dH, the activation energy (in eV)
print("intercept alpha:", round(alpha, 4), "   slope on tf (dH):", round(dh, 4))


# 5. Predict normal use #############################################

# Predict characteristic life at a normal 25 C, then its acceleration factor
use = pd.DataFrame({"temp": [25]})
use = use.assign(tf = tf(use["temp"]))
use = use.assign(c_hat = np.exp(alpha + dh * use["tf"]))
use = use.assign(af = use["c_hat"] / c_125,
                 # Chance a cell fails within 10 years (87,600 hours) at 25 C
                 f_10_years = weibull_min.cdf(10 * 8760, c = cells["m"].mean(), scale = use["c_hat"]))

print(use)


# 6. Plot it ########################################################

# Three ovens on a straight line, and the 25 C prediction far out on it
x = np.linspace(cells["tf"].min(), use["tf"].max(), 50)
plt.figure()
plt.plot(x, alpha + dh * x, color = "steelblue")
plt.scatter(cells["tf"], np.log(cells["c"]), color = "black", s = 40)
plt.scatter(use["tf"], np.log(use["c_hat"]), facecolors = "white", edgecolors = "black", s = 70)
plt.xlabel("Temperature factor, TF = 1/(kT)")
plt.ylabel("ln(characteristic life c, hours)")
plt.title("Three ovens, and the 25 C prediction (open point)")
plt.show()

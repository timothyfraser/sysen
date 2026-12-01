# 14_workshop_faulttree.py
# Fault Tree Analysis by Hand: from a Tree to the Chance of its Top Event over Time
# Tim Fraser

# ---- Stage 1: Packages and the tree ----
# Load packages
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Our fault tree (MOCUS Example 1):
#
#                T
#                |
#            G1 (AND)
#           /        \
#      G2 (OR)      G3 (OR)
#      /    \       /    \
#     A      B     A      C
#
# T fails if G2 AND G3 fail. G2 fails if A OR B fails. G3 fails if A OR C fails.
# Boolean form: T = (A + B) * (A + C) = A + B * C
# Minimal cut sets: {A} and {B, C}
# Either A fails on its own, or B and C fail together.
cut_sets = [["A"], ["B", "C"]]
print(cut_sets)

# ---- Stage 2: The tree as a function ----
# Write the top event as a function of each event's probability, using the cut sets.
# AND multiplies: P(B and C) = b * c
# OR of the cut sets: 1 minus the product of their complements
def f(a, b, c):
  prob_top = 1 - (1 - a) * (1 - b * c)
  return prob_top

# For example, given these probabilities...
print(round(f(a = 0.05, b = 0.10, c = 0.20), 6))

# The rare-event approximation just adds up the cut sets.
# Close, and a little high, when the probabilities are small.
print(round(0.05 + 0.10 * 0.20, 6))

# ---- Stage 3: Every combination ----
# Every combination of events failing (1) or not (0): 2^3 = 8 rows
combos = pd.DataFrame({"a": [0, 1]}).merge(
  pd.DataFrame({"b": [0, 1]}), how = "cross").merge(
  pd.DataFrame({"c": [0, 1]}), how = "cross")
# Use the boolean form to get the top event: 1 = failure, 0 = no failure
combos = combos.assign(top = (combos["a"] | (combos["b"] & combos["c"])).astype(int))

# Keep the rows where the top event fails.
# Each one contains a cut set: A, or B and C together.
print(combos[combos["top"] == 1])

# ---- Stage 4: Over time ----
# Failure rates per hour for each event
lambda_a = 0.0001
lambda_b = 0.0002
lambda_c = 0.00005

# Probability each event has happened by hour t, from the exponential CDF
# (R's pexp(t, rate) is 1 - exp(-rate * t))
probs = pd.DataFrame({"t": np.arange(0, 1001, 10)})
probs = probs.assign(
  prob_a = 1 - np.exp(-lambda_a * probs["t"]),
  prob_b = 1 - np.exp(-lambda_b * probs["t"]),
  prob_c = 1 - np.exp(-lambda_c * probs["t"]))
# Then put them through the tree
probs = probs.assign(prob_top = f(a = probs["prob_a"], b = probs["prob_b"], c = probs["prob_c"]))

# Check out the chance of the top event at 500 hours
print(probs[probs["t"] == 500])

# ---- Stage 5: Simulate uncertainty ----
rng = np.random.default_rng(5300)
# We are not sure of our failure rates. Simulate 1000 of each,
# with a standard deviation of 10% of the rate.
sims = pd.DataFrame({
  "reps": np.arange(1, 1001),
  "lambda_a": rng.normal(loc = 0.0001, scale = 0.1 * 0.0001, size = 1000),
  "lambda_b": rng.normal(loc = 0.0002, scale = 0.1 * 0.0002, size = 1000),
  "lambda_c": rng.normal(loc = 0.00005, scale = 0.1 * 0.00005, size = 1000)
})
# For each simulation, one row per hour: a cross join
sims = sims.merge(pd.DataFrame({"t": np.arange(0, 1001, 10)}), how = "cross")
sims = sims.assign(prob_top = f(a = 1 - np.exp(-sims["lambda_a"] * sims["t"]),
                                b = 1 - np.exp(-sims["lambda_b"] * sims["t"]),
                                c = 1 - np.exp(-sims["lambda_c"] * sims["t"])))

# For each hour, get the mean and the 95% interval across simulations
stat = sims.groupby("t")["prob_top"].agg(
  mean = "mean",
  lower = lambda x: x.quantile(0.025),
  upper = lambda x: x.quantile(0.975)).reset_index()

# Check out the top event at 500 hours, with its uncertainty
print(stat[stat["t"] == 500])

# ---- Stage 6: Plot it ----
# The chance of the top event over time, with a 95% band
plt.figure()
plt.fill_between(stat["t"], stat["lower"], stat["upper"], color = "steelblue", alpha = 0.3)
plt.plot(stat["t"], stat["mean"], color = "steelblue", linewidth = 2)
plt.xlabel("Hours")
plt.ylabel("Probability of top event (95% interval)")
plt.title("Chance the top event has happened by hour t")
plt.show()

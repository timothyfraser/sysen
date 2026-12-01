#' @name 14_workshop_faulttree.R
#' @title Fault Tree Analysis by Hand: from a Tree to the Chance of its Top Event over Time
#' @author Tim Fraser

# ---- Stage 1: Packages and the tree ----
# Load packages
library(dplyr)
library(ggplot2)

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
cut_sets = list(c("A"), c("B", "C"))
cut_sets

# ---- Stage 2: The tree as a function ----
# Write the top event as a function of each event's probability, using the cut sets.
# AND multiplies: P(B and C) = b * c
# OR of the cut sets: 1 minus the product of their complements
f = function(a, b, c){
  prob_top = 1 - (1 - a) * (1 - b * c)
  return(prob_top)
}

# For example, given these probabilities...
f(a = 0.05, b = 0.10, c = 0.20)

# The rare-event approximation just adds up the cut sets.
# Close, and a little high, when the probabilities are small.
0.05 + 0.10 * 0.20

# ---- Stage 3: Every combination ----
# Every combination of events failing (1) or not (0): 2^3 = 8 rows
combos = tidyr::expand_grid(a = c(0, 1), b = c(0, 1), c = c(0, 1)) %>%
  # Use the boolean form to get the top event: 1 = failure, 0 = no failure
  mutate(top = as.numeric(a | (b & c)))

# Keep the rows where the top event fails.
# Each one contains a cut set: A, or B and C together.
combos %>% filter(top == 1)

# ---- Stage 4: Over time ----
# Failure rates per hour for each event
lambda_a = 0.0001
lambda_b = 0.0002
lambda_c = 0.00005

# Probability each event has happened by hour t, from the exponential CDF
probs = tibble(t = seq(from = 0, to = 1000, by = 10)) %>%
  mutate(prob_a = pexp(t, rate = lambda_a),
         prob_b = pexp(t, rate = lambda_b),
         prob_c = pexp(t, rate = lambda_c),
         # Then put them through the tree
         prob_top = f(a = prob_a, b = prob_b, c = prob_c))

# Check out the chance of the top event at 500 hours
probs %>% filter(t == 500)

# ---- Stage 5: Simulate uncertainty ----
set.seed(5300)
# We are not sure of our failure rates. Simulate 1000 of each,
# with a standard deviation of 10% of the rate.
stat = tibble(
  reps = 1:1000,
  lambda_a = rnorm(n = 1000, mean = 0.0001, sd = 0.1 * 0.0001),
  lambda_b = rnorm(n = 1000, mean = 0.0002, sd = 0.1 * 0.0002),
  lambda_c = rnorm(n = 1000, mean = 0.00005, sd = 0.1 * 0.00005)
) %>%
  # For each simulation...
  group_by(reps) %>%
  # reframe() returns MANY rows per group: one per hour
  reframe(
    t = seq(from = 0, to = 1000, by = 10),
    prob_top = f(a = pexp(t, rate = lambda_a),
                 b = pexp(t, rate = lambda_b),
                 c = pexp(t, rate = lambda_c))
  ) %>%
  # For each hour, get the mean and the 95% interval across simulations
  group_by(t) %>%
  summarize(
    mean = mean(prob_top),
    lower = quantile(prob_top, probs = 0.025),
    upper = quantile(prob_top, probs = 0.975)
  )

# Check out the top event at 500 hours, with its uncertainty
stat %>% filter(t == 500)

# ---- Stage 6: Plot it ----
# The chance of the top event over time, with a 95% band
ggplot() +
  geom_ribbon(data = stat, mapping = aes(x = t, ymin = lower, ymax = upper),
              fill = "steelblue", alpha = 0.3) +
  geom_line(data = stat, mapping = aes(x = t, y = mean),
            color = "steelblue", linewidth = 1) +
  theme_classic(base_size = 14) +
  labs(x = "Hours", y = "Probability of top event (95% interval)",
       title = "Chance the top event has happened by hour t")

#' @name 10_workshop_arrhenius.R
#' @title From Failure Times to an Arrhenius Prediction, Stage by Stage
#' @description
#' Thirty capacitors baked in each of three ovens (85, 105 and 125 degrees C)
#' until they failed. We fit a Weibull to each oven, compare them with
#' acceleration factors, fit the Arrhenius line through log(c) and the
#' temperature factor, then predict life at a normal 25 degrees C.
#' The data in workshops/capacitor_cells.csv is hypothetical.
#' Run this file from the top of the project folder, section by section.


# 1. Packages and data ##############################################

# Load packages
library(dplyr)
library(readr)
library(ggplot2)

# Load our helper functions
source("functions/functions_mle.R")

# Load data: one row per capacitor, its oven temperature, and its hours to failure
d = read_csv("workshops/capacitor_cells.csv")
d


# 2. Fit the three ovens ############################################

# get_mle() takes a vector of failure times and finds the most likely Weibull.
# One call per oven: shape m and characteristic life c.
cells = d %>%
  group_by(temp) %>%
  reframe(get_mle(hours, dist = "weibull"))

cells %>% select(temp, m, c)


# 3. Acceleration factors ###########################################

# How many times longer does a cell last at each temperature than at 125 C?
cells %>%
  mutate(af_vs_125 = c / c[temp == 125]) %>%
  select(temp, c, af_vs_125)


# 4. Arrhenius: fit the line ########################################

# Let's calculate temperature factor 'tf',
# so we only have to supply a temperature in Celsius
tf = function(temp){
  k = 1 / 11605   # Get Boltzmann's constant
  1 / (k * (temp + 273.15)) # Get TF!
}

cells = cells %>% mutate(tf = tf(temp))

# The Arrhenius model is a straight line: log(c) = alpha + dH * tf
m1 = lm(log(c) ~ tf, data = cells)
# The slope on tf is dH, the activation energy (in eV)
m1


# 5. Predict normal use #############################################

# Predict characteristic life at a normal 25 C, then its acceleration factor
use = tibble(temp = 25) %>%
  mutate(tf = tf(temp),
         c_hat = exp(predict(m1, newdata = tibble(tf = tf))),
         af = c_hat / cells$c[cells$temp == 125],
         # Chance a cell fails within 10 years (87,600 hours) at 25 C
         f_10_years = pweibull(10 * 8760, shape = mean(cells$m), scale = c_hat))

use %>% print(width = Inf)


# 6. Plot it ########################################################

# Three ovens on a straight line, and the 25 C prediction far out on it
ggplot() +
  geom_smooth(data = cells, mapping = aes(x = tf, y = log(c)),
              method = "lm", formula = y ~ x, se = FALSE, fullrange = TRUE,
              color = "steelblue") +
  geom_point(data = cells, mapping = aes(x = tf, y = log(c)), size = 3) +
  geom_point(data = use, mapping = aes(x = tf, y = log(c_hat)),
             shape = 21, size = 4, fill = "white") +
  scale_x_continuous(limits = range(c(cells$tf, use$tf))) +
  theme_classic(base_size = 14) +
  labs(x = "Temperature factor, TF = 1/(kT)",
       y = "ln(characteristic life c, hours)",
       subtitle = "Three ovens, and the 25 C prediction (open point)")

# slides_workshop_10_cells.R -------------------------------------------------
#
# Makes workshops/capacitor_cells.csv: a small, hypothetical life test for
# Lesson 14 (Physical Acceleration Models). 30 capacitors in each of three
# ovens (85, 105, 125 C); the column `hours` is each unit's hours to failure.
#
# Truth behind the data: failure times are Weibull with shape m = 1.5, and the
# characteristic life c shrinks with temperature by the Arrhenius rule
#   c(T) = 6000 * exp(dH * (TF(T) - TF(85)))   with TF(T) = 1 / (k * (T + 273.15)),
# dH = 0.9 eV and k = 1/11605 eV per kelvin. That is about 6000, 1283 and
# 321 hours at 85, 105 and 125 C.
#
# Run it from the top of the repo:
#   Rscript functions/slides_workshop_10_cells.R
#
# The script then CHECKS that the data fit: every oven should look Weibull
# (shape 1.2 to 1.9, Weibull log-likelihood within 2 of the best family),
# c should fall as the oven gets hotter, and a line of ln(c) on TF should
# give a slope near dH (0.75 to 1.05).
# Seed note: seed 5300 passed every check, so no other seed was tried.

library(dplyr)
library(readr)
library(tibble)
library(tidyr)

m = 1.5
c_85 = 6000
dh = 0.9
k = 1 / 11605
tf = function(temp){ 1 / (k * (temp + 273.15)) }
char_life = function(temp){ c_85 * exp(dh * (tf(temp) - tf(85))) }
seed = 5300

set.seed(seed)
cells = tibble(temp = rep(c(85, 105, 125), each = 30)) %>%
  mutate(unit = row_number(),
         hours = round(rweibull(n(), shape = m, scale = char_life(temp)), 1)) %>%
  select(unit, temp, hours)

write_csv(cells, "workshops/capacitor_cells.csv")

# ---- Check that it fits -----------------------------------------------------
source("functions/functions_mle.R")

fits = cells %>%
  group_by(temp) %>%
  reframe(bind_rows(lapply(c("weibull", "exponential", "gamma", "lognormal"),
                           function(d){ get_mle(t = hours, dist = d) %>% mutate(n = length(hours)) })))

wide = fits %>%
  select(temp, dist, loglik) %>%
  pivot_wider(names_from = dist, values_from = loglik, names_prefix = "ll_")
weib = fits %>% filter(dist == "weibull") %>% select(temp, n, m, c)
check = weib %>% left_join(wide, by = "temp") %>%
  mutate(best = pmax(ll_weibull, ll_exponential, ll_gamma, ll_lognormal),
         gap = best - ll_weibull,
         ok_shape = m > 1.2 & m < 1.9,
         ok_gap = gap < 2)
print(as.data.frame(check), digits = 5)

fit_c = weib %>% mutate(tf = tf(temp), ln_c = log(c))
ok_fall = all(diff(fit_c$c) < 0)
line = lm(ln_c ~ tf, data = fit_c)
d_hat = unname(coef(line)["tf"])
c_25 = exp(predict(line, newdata = tibble(tf = tf(25))))
cat("\nSlope (dH estimate):", round(d_hat, 3), "\n")
cat("Predicted c at 25 C:", round(c_25), "hours\n")
cat("AF 85/125:", round(weib$c[1] / weib$c[3], 1), " AF 105/125:", round(weib$c[2] / weib$c[3], 1), "\n")

passed = all(check$ok_shape, check$ok_gap, ok_fall, d_hat > 0.75, d_hat < 1.05)
cat("ALL CHECKS PASS:", passed, "\n")
if(!passed){ stop("The data do not fit: try the next seed.") }

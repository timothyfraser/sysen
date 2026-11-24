# slides_workshop_10_figs.R ---------------------------------------------------
#
# Feeds: Lesson 14 (Physical Acceleration Models) slides. Three figures made
# from the hypothetical capacitor life test in workshops/capacitor_cells.csv
# (30 units in each of three ovens: 85, 105 and 125 C). The data are read from
# the CSV, never re-simulated.
#   gen_two_cells.png      Weibull CDFs of the 85 C and 125 C ovens; the gap
#                          between them at F = 0.632 is the acceleration factor
#   gen_arrhenius_line.png ln(c) of the three ovens against TF = 1/(kT), with
#                          the fitted line carried down to normal use (25 C)
#   gen_ex1_curve.png Example 1: lambda_s = 1/4500, AF = 35, F_U(t)
# Run from the top of the repo:
#   Rscript functions/slides_workshop_10_figs.R
# Writes the three PNGs into docs-v3/images/slides/workshop-10/

library(dplyr)
library(readr)
library(tibble)
library(ggplot2)
source("functions/functions_mle.R")

red = "#B31B1B"
grey = "#4a4a4a"
out = "docs-v3/images/slides/workshop-10/"
k = 1 / 11605
tf = function(temp){ 1 / (k * (temp + 273.15)) }
save = function(g, name){
  ggsave(g, filename = paste0(out, name), width = 8.5, height = 5.2, dpi = 200, bg = "white")
}
th = theme_minimal(base_size = 22) + theme(legend.position = "none")

cells = read_csv("workshops/capacitor_cells.csv", show_col_types = FALSE)

# Weibull fit per oven (one row each)
fits = cells %>%
  group_by(temp) %>%
  reframe(get_mle(t = hours, dist = "weibull") %>% select(m, c))
c_of = function(tp){ fits$c[fits$temp == tp] }
m_of = function(tp){ fits$m[fits$temp == tp] }

# a. where an acceleration factor comes from ----------------------------------
two = cells %>% filter(temp %in% c(85, 125)) %>%
  mutate(Oven = factor(paste(temp, "C"), levels = c("125 C", "85 C"))) %>%
  group_by(Oven) %>% arrange(hours, .by_group = TRUE) %>%
  mutate(F = (row_number() - 0.3) / (n() + 0.4)) %>% ungroup()
curves = fits %>% filter(temp %in% c(85, 125)) %>%
  mutate(Oven = factor(paste(temp, "C"), levels = c("125 C", "85 C"))) %>%
  group_by(Oven) %>%
  reframe(hours = 10^seq(1, 4.4, length.out = 300), F = pweibull(hours, shape = m, scale = c))
af = c_of(85) / c_of(125)
cols = c(`125 C` = red, `85 C` = grey)
g = ggplot() +
  geom_line(data = curves, aes(x = hours, y = F, color = Oven), linewidth = 1.6) +
  geom_point(data = two, aes(x = hours, y = F, color = Oven), size = 2.6, alpha = 0.8) +
  annotate("segment", x = c_of(125), xend = c_of(85), y = 0.632, yend = 0.632,
           arrow = arrow(ends = "both", length = unit(0.12, "inches")), linewidth = 1) +
  annotate("text", x = 800, y = 0.36, size = 5.5, fontface = "bold",
           label = paste0("AF = c85 / c125 = ", format(round(af, 1), nsmall = 1))) +
  annotate("text", x = c_of(125) * 0.55, y = 0.93, label = "125 C", color = red, size = 7, hjust = 1) +
  annotate("text", x = c_of(85) * 1.15, y = 0.45, label = "85 C", color = grey, size = 7, hjust = 0) +
  scale_color_manual(values = cols) +
  scale_x_log10(breaks = c(10, 100, 1000, 10000), labels = scales::comma) +
  labs(x = "Hours to failure (log scale)", y = "Share failed, F(t)") + th
save(g, "gen_two_cells.png")

# b. the Arrhenius line --------------------------------------------------------
pts = fits %>% mutate(tf = tf(temp), ln_c = log(c), lab = paste(temp, "C"))
line = lm(ln_c ~ tf, data = pts)
dh = unname(coef(line)["tf"])
tf_use = tf(25)
use = tibble(tf = tf_use, ln_c = unname(predict(line, newdata = tibble(tf = tf_use))))
g = ggplot(pts, aes(x = tf, y = ln_c)) +
  geom_segment(data = tibble(x = min(pts$tf), xend = tf_use), inherit.aes = FALSE,
               aes(x = x, xend = xend, y = predict(line, tibble(tf = x)), yend = predict(line, tibble(tf = xend))),
               color = red, linewidth = 1.6) +
  geom_point(color = red, size = 5) +
  geom_text(aes(label = lab), nudge_y = 0.7, nudge_x = -0.6, size = 7, color = red) +
  geom_point(data = use, shape = 21, size = 6, stroke = 1.6, fill = "white", color = grey) +
  annotate("segment", x = tf_use, xend = tf_use, y = use$ln_c - 0.4, yend = 11.2, color = grey, linewidth = 0.8) +
  annotate("text", x = 40, y = 10.5, label = "normal use, 25 C", size = 7, color = grey, hjust = 1) +
  annotate("text", x = 33, y = 7, size = 7, hjust = 0, color = red, fontface = "bold",
           label = paste0("slope = dH = ", format(round(dh, 2), nsmall = 2))) +
  scale_x_continuous(limits = c(28.5, 40)) +
  labs(x = "Temperature factor, TF = 1/(kT)", y = "ln(characteristic life c, hours)") + th
save(g, "gen_arrhenius_line.png")

# c. Example 1: lambda_s = 1/4500, AF = 35 -------------------------------------
lambda_u = (1 / 4500) / 35
curve = tibble(t = seq(0, 60000, length.out = 300)) %>% mutate(F = 1 - exp(-lambda_u * t))
pt = tibble(t = 40000, F = 1 - exp(-lambda_u * 40000))
g = ggplot(curve, aes(x = t, y = F)) +
  geom_line(color = red, linewidth = 1.6) +
  geom_segment(data = pt, aes(x = t, xend = t, y = 0, yend = F), color = grey, linetype = "dashed", linewidth = 1) +
  geom_point(data = pt, size = 5, color = grey) +
  annotate("text", x = 40000 - 1500, y = pt$F + 0.06, hjust = 1, size = 7, color = grey, fontface = "bold",
           label = paste0(format(round(100 * pt$F, 1), nsmall = 1), "% failed by 40,000 hours")) +
  scale_x_continuous(labels = scales::comma) +
  scale_y_continuous(limits = c(0, 0.6)) +
  labs(x = "Hours of normal use", y = "Share failed, F(t)") + th
save(g, "gen_ex1_curve.png")
cat("AF 85/125 =", round(af, 2), " dH =", round(dh, 3), " F(40000) =", round(pt$F, 4), "\n")

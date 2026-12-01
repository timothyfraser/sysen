# slides_recitation_9_tidyfault.R
# Reproduces every output on the "Coding Fault Trees" slides (Workshop 14).
# Run from the root of the sysen repo:  Rscript functions/slides_recitation_9_tidyfault.R
# Needs tidyfault, once:
#   install.packages("devtools")
#   devtools::install_github("timothyfraser/tidyfault")
# The tree is MOCUS Example 1, with basic events 1, 2, 3 named A, B, C.

# ---- Slide: tidyfault, from tables to cut sets ----
library(tidyfault); library(dplyr); library(readr)
nodes = read_csv("workshops/fault_tree_small_nodes.csv")
edges = read_csv("workshops/fault_tree_small_edges.csv")
gates = curate(nodes = nodes, edges = edges)  # 1. gates
gates
equation = gates %>% equate()  # 2. boolean equation
equation
gates %>% concentrate()  # 3. minimal cut sets

# ---- Slide: tidyfault, the chance of the top event ----
# 4. formulate(): a function of A, B, C
f = equation %>% formulate()
# 5. calculate(): all 8 combinations; keep the failures
f %>% calculate() %>% filter(outcome == 1)
# 6. quantify(): P(top event)
quantify(f, c(A = 0.05, B = 0.10, C = 0.20), prob = TRUE)

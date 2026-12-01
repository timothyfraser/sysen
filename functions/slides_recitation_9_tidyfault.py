# slides_recitation_9_tidyfault.py
# Reproduces every output on the "Coding Fault Trees" slides (Workshop 14),
# with the Python port of tidyfault in functions/tidyfault (pandas + numpy only).
# Run from the root of the sysen repo:  python functions/slides_recitation_9_tidyfault.py
# The tree is MOCUS Example 1, with basic events 1, 2, 3 named A, B, C.

# ---- Slide: tidyfault, from tables to cut sets ----
import sys; sys.path.insert(0, "functions")
import pandas as pd; import tidyfault as tf
nodes = pd.read_csv("workshops/fault_tree_small_nodes.csv")
edges = pd.read_csv("workshops/fault_tree_small_edges.csv")
gates = tf.curate(nodes, edges)  # 1. gates
print(gates)
equation = tf.equate(gates)  # 2. boolean equation
print(repr(equation))
print(tf.concentrate(gates, top = "and"))  # 3. minimal cut sets

# ---- Slide: tidyfault, the chance of the top event ----
# 4. formulate(): a function of A, B, C
f = tf.formulate(equation)
# 5. calculate(): all 8 combinations; keep the failures
truth = tf.calculate(f)
print(truth.query("outcome == 1"))
# 6. quantify(): P(top); P(A), P(B), P(C) in order
print(tf.quantify(f, [0.05, 0.10, 0.20], prob = True))

# slides_workshop_10_figs.py --------------------------------------------------
# Python twin of slides_workshop_10_figs.R (pandas + plotnine). Three figures
# for Lesson 14 (Physical Acceleration Models), made from the hypothetical
# capacitor life test in workshops/capacitor_cells.csv (read, never re-simulated).
# Run from the top of the repo:
#   python -X utf8 -P functions/slides_workshop_10_figs.py
# Writes gen_two_cells_py.png, gen_arrhenius_line_py.png, gen_ex1_curve_py.png
# into docs-v3/images/slides/workshop-10/
import sys
import numpy as np
import pandas as pd
from scipy.stats import weibull_min
from plotnine import *
sys.path.append("functions")
from functions_mle import get_mle

red, grey = "#B31B1B", "#4a4a4a"
out = "docs-v3/images/slides/workshop-10/"
k = 1 / 11605
def tf(temp):
    return 1 / (k * (np.asarray(temp, dtype=float) + 273.15))
def save(g, name):
    g.save(out + name, width=8.5, height=5.2, dpi=200, verbose=False)
th = theme_minimal(base_size=20) + theme(legend_position="none", plot_margin=0.01)

cells = pd.read_csv("workshops/capacitor_cells.csv")
fits = (cells.groupby("temp")
        .apply(lambda d: get_mle(t=list(d["hours"]), dist="weibull").iloc[0][["m", "c"]].astype(float),
               include_groups=False)
        .reset_index())
c_of = lambda tp: float(fits.loc[fits["temp"] == tp, "c"].iloc[0])

# a. where an acceleration factor comes from
two = (cells[cells["temp"].isin([85, 125])]
       .assign(Oven=lambda d: d["temp"].astype(str) + " C")
       .sort_values(["temp", "hours"])
       .assign(F=lambda d: d.groupby("temp").cumcount().add(1).sub(0.3).div(d.groupby("temp")["hours"].transform("size").add(0.4))))
hrs = 10 ** np.linspace(1, 4.4, 300)
curves = pd.concat([
    pd.DataFrame({"hours": hrs, "F": weibull_min.cdf(hrs, c=r.m, scale=r.c), "Oven": f"{int(r.temp)} C"})
    for r in fits[fits["temp"].isin([85, 125])].itertuples()])
af = c_of(85) / c_of(125)
cols = {"125 C": red, "85 C": grey}
g = (ggplot()
     + geom_line(curves, aes("hours", "F", color="Oven"), size=1.6)
     + geom_point(two, aes("hours", "F", color="Oven"), size=2.6, alpha=0.8)
     + annotate("segment", x=c_of(125), xend=c_of(85), y=0.632, yend=0.632, size=1,
                arrow=arrow(ends="both", length=0.12, angle=25))
     + annotate("text", x=880, y=0.36, size=12.5, fontweight="bold", label=f"AF = c85 / c125 = {af:.1f}")
     + annotate("text", x=c_of(125) * 0.55, y=0.93, label="125 C", color=red, size=18, ha="right")
     + annotate("text", x=c_of(85) * 1.15, y=0.45, label="85 C", color=grey, size=18, ha="left")
     + scale_color_manual(values=cols)
     + scale_x_log10(breaks=[10, 100, 1000, 10000], labels=["10", "100", "1,000", "10,000"])
     + labs(x="Hours to failure (log scale)", y="Share failed, F(t)") + th)
save(g, "gen_two_cells_py.png")

# b. the Arrhenius line
pts = fits.assign(tf=tf(fits["temp"]), ln_c=np.log(fits["c"]), lab=lambda d: d["temp"].astype(int).astype(str) + " C")
slope, intercept = np.polyfit(pts["tf"], pts["ln_c"], 1)
tf_use = float(tf(25)); ln_use = intercept + slope * tf_use
seg = pd.DataFrame({"x": [pts["tf"].min()], "xend": [tf_use],
                    "y": [intercept + slope * pts["tf"].min()], "yend": [ln_use]})
g = (ggplot(pts, aes("tf", "ln_c"))
     + geom_segment(seg, aes(x="x", xend="xend", y="y", yend="yend"), color=red, size=1.6, inherit_aes=False)
     + geom_point(color=red, size=5)
     + geom_text(aes(label="lab"), nudge_y=0.7, nudge_x=-0.6, size=18, color=red)
     + geom_point(pd.DataFrame({"tf": [tf_use], "ln_c": [ln_use]}), shape="o", size=6, stroke=1.6, fill="white", color=grey)
     + annotate("segment", x=tf_use, xend=tf_use, y=ln_use - 0.4, yend=11.2, color=grey, size=0.8)
     + annotate("text", x=40, y=10.5, label="normal use, 25 C", size=18, color=grey, ha="right")
     + annotate("text", x=33, y=7, size=18, ha="left", color=red, fontweight="bold", label=f"slope = dH = {slope:.2f}")
     + scale_x_continuous(limits=(28.5, 40))
     + labs(x="Temperature factor, TF = 1/(kT)", y="ln(characteristic life c, hours)") + th)
save(g, "gen_arrhenius_line_py.png")

# c. Example 1: lambda_s = 1/4500, AF = 35
lam_u = (1 / 4500) / 35
curve = pd.DataFrame({"t": np.linspace(0, 60000, 300)}).assign(F=lambda d: 1 - np.exp(-lam_u * d["t"]))
f40 = 1 - np.exp(-lam_u * 40000)
pt = pd.DataFrame({"t": [40000], "F": [f40]})
g = (ggplot(curve, aes("t", "F"))
     + geom_line(color=red, size=1.6)
     + geom_segment(pt, aes(x="t", xend="t", y=0, yend="F"), color=grey, linetype="dashed", size=1, inherit_aes=False)
     + geom_point(pt, size=5, color=grey)
     + annotate("text", x=38500, y=f40 + 0.06, ha="right", size=18, color=grey, fontweight="bold",
                label=f"{100 * f40:.1f}% failed by 40,000 hours")
     + scale_x_continuous(labels=lambda v: [f"{int(x):,}" for x in v])
     + scale_y_continuous(limits=(0, 0.6))
     + labs(x="Hours of normal use", y="Share failed, F(t)") + th)
save(g, "gen_ex1_curve_py.png")
print("AF 85/125 =", round(af, 2), " dH =", round(float(slope), 3), " F(40000) =", round(float(f40), 4))

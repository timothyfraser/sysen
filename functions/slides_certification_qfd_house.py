"""House of Quality figure for the last-class deck (slides/45_slides_certification.html).

Rebuilds the 2025 scanned figure (Quality Function Deployment, Case Study: Manufacturing)
as an inline SVG with selectable text. The matrix below was read from the scan and is
checked against the scan's own "Technical importance" rows: with very strong = 5,
strong = 3, weak = 1, the weighted column sums must equal the printed absolute
importance, and their ranks the printed relative importance. The script refuses to
write a figure whose matrix does not reproduce those rows.

Usage:  python functions/slides_certification_qfd_house.py OUT_DIR
Writes: OUT_DIR/qfd_house.svg and OUT_DIR/qfd_house_annotated.svg (paste inline in the deck).
"""
import sys, os

HOWS = ["GD time", "GD geom.", "GD atm.", "Belt s'pd.", "Air press.", "Target I", "Bkgd. P", "Shields", "Layers", "Cool t"]
DIRECTION = ["down", "0", "0", "up", "0", "down", "up", "0", "0", "down"]   # preferred direction row
# (subgroup, what, importance, {how index: strength}); V = very strong, S = strong, W = weak
V, S, W = "V", "S", "W"
WHATS = [
    ("Superior adhesion", "Tape pull-slides", 7, {1: V, 3: V, 4: V, 8: V}),
    ("Superior adhesion", "Tape pull-plates", 9, {1: V, 7: W}),
    ("Superior adhesion", "Low metal stress", 3, {3: V, 4: V, 5: V, 7: S, 8: V}),
    ("Uniform line width", "Target thickness", 6, {3: V, 4: S, 5: V, 7: S}),
    ("Uniform line width", "Uniform thickness", 5, {}),
    ("Uniform line width", "Target etch rate", 4, {1: S, 3: V, 4: V, 5: S}),
    ("Uniform line width", "Uniform etch rate", 8, {}),
    ("Uniform line width", "Uniform stress", 4, {4: S, 5: S}),
    ("Uniform line width", "Low S/S temp.", 2, {0: S, 3: V, 4: V, 5: S, 8: V}),
    ("No opens", "Uniform thickness", 5, {}),
]
IMPORTANCE_ABS = [6, 92, None, 110, 110, 75, None, 36, 60, None]   # as printed on the scan
IMPORTANCE_REL = [7, 3, None, 1, 1, 4, None, 6, 5, None]
# roof: (how i, how j) 0-indexed -> number of x marks (3: p < 0.001, 2: p < 0.01, 1: p < 0.05)
ROOF = {(1, 7): 1, (3, 8): 1, (3, 7): 1, (4, 8): 3, (5, 8): 3, (1, 4): 2, (1, 3): 3, (3, 5): 1, (3, 4): 3, (5, 7): 1, (7, 8): 1}
WEIGHT = {V: 5, S: 3, W: 1}


def check():
    sums = [sum(imp * WEIGHT[rel[c]] for _, _, imp, rel in WHATS if c in rel) for c in range(10)]
    for c, (got, want) in enumerate(zip(sums, IMPORTANCE_ABS)):
        assert got == (want or 0), f"qfd house: column {HOWS[c]} sums to {got}, the scan prints {want}"
    order = sorted({s for s in sums if s}, reverse=True)
    for c, want in enumerate(IMPORTANCE_REL):
        if want is not None:
            got = 1 + sum(1 for s in sums if s > sums[c])
            assert got == want, f"qfd house: column {HOWS[c]} ranks {got}, the scan prints {want}"
    return sums


def svg(annotated=False, uid="hq"):
    check()
    X0, CW, NC = 330, 44, 10
    BASE = 228
    DIR_H, HDR_H = 34, 110
    R0 = BASE + DIR_H + HDR_H                      # 372
    RH = [30] * 9 + [48]
    RY = [R0 + sum(RH[:i]) for i in range(11)]      # row tops, last = bottom
    T0 = RY[10]; TH = 30
    H = T0 + 2 * TH + 6
    XR = X0 + CW * NC                               # 770
    vbw = 1160 if annotated else 870
    ink = "#1d1d1f"
    o = []
    a = o.append
    a(f'<svg class="fig" viewBox="-40 0 {vbw} {H}" role="img" aria-label="House of Quality: customer wants (Whats) down the left with importance scores, process and design requirements (Hows) across the top, relationship symbols in the grid, correlations in the roof, technical importance along the bottom" '
      f'style="display:block;margin:0 auto;height:498px;width:auto;max-width:100%;font-family:inherit" fill="{ink}">')
    a(f'<defs><marker id="{uid}-ak" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{ink}"/></marker>'
      f'<marker id="{uid}-ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="var(--red)"/></marker></defs>')
    # tints (the 2025 slide marked the Whats and the Hows in pale red)
    a(f'<rect x="28" y="{R0}" width="{X0-28}" height="{T0-R0}" fill="var(--red-tint)"/>')
    a(f'<rect x="{X0}" y="{BASE+DIR_H}" width="{CW*NC}" height="{HDR_H}" fill="var(--red-tint)"/>')
    g = f'stroke="{ink}" fill="none"'
    # roof
    apex = (X0 + CW * NC / 2, BASE - CW * NC / 2)
    a(f'<g {g} stroke-width="1.3">')
    a(f'<path d="M{X0},{BASE} L{apex[0]},{apex[1]} L{XR},{BASE}" stroke-width="2"/>')
    for k in range(1, NC):
        xk = X0 + CW * k
        t = (XR - xk) / 2; a(f'<line x1="{xk}" y1="{BASE}" x2="{xk+t}" y2="{BASE-t}"/>')
        t = (xk - X0) / 2; a(f'<line x1="{xk}" y1="{BASE}" x2="{xk-t}" y2="{BASE-t}"/>')
    a('</g>')
    for (i, j), n in ROOF.items():
        cx = X0 + CW / 2 * (i + j + 1); cy = BASE - CW / 2 * (j - i)
        # big enough to read from the back row; two and three marks are stacked as on the scan
        pos = {1: [(0, 8, 26)], 2: [(-6, 2, 19), (6, 13, 19)], 3: [(0, -1, 17), (-7, 13, 17), (7, 13, 17)]}[n]
        for dx, dy, fs in pos:
            a(f'<text x="{cx+dx}" y="{cy+dy}" text-anchor="middle" font-size="{fs}" font-weight="900">×</text>')
    a(f'<text x="470" y="78" text-anchor="end" font-size="18">Correlations</text>')
    for k, (marks, p) in enumerate((("×××", "&lt; 0.001"), ("××", "&lt; 0.01"), ("×", "&lt; 0.05"))):
        a(f'<text x="716" y="{58+30*k}" text-anchor="end" font-size="21" font-weight="900" letter-spacing="-1">{marks}</text><text x="726" y="{58+30*k}" font-size="19">{p}</text>')
    # grid: direction row, header row, rows, technical importance
    a(f'<g {g} stroke-width="1">')
    for k in range(NC + 1):
        a(f'<line x1="{X0+CW*k}" y1="{BASE}" x2="{X0+CW*k}" y2="{T0+2*TH}"/>')
    for y in [BASE + DIR_H] + RY[1:10] + [T0 + TH]:
        a(f'<line x1="{X0}" y1="{y}" x2="{XR}" y2="{y}"/>')
    for i in range(1, 10):                                   # what rows, left block
        a(f'<line x1="62" y1="{RY[i]}" x2="{X0}" y2="{RY[i]}"/>')
    a(f'<line x1="28" y1="{RY[3]}" x2="62" y2="{RY[3]}"/><line x1="28" y1="{RY[9]}" x2="62" y2="{RY[9]}"/>')
    a(f'<line x1="28" y1="{R0}" x2="28" y2="{T0}"/><line x1="62" y1="{R0}" x2="62" y2="{T0}"/><line x1="288" y1="{R0}" x2="288" y2="{T0}"/>')
    a(f'<line x1="0" y1="{BASE}" x2="{X0}" y2="{R0}"/>')                       # the header diagonal
    a(f'<line x1="150" y1="{T0}" x2="150" y2="{T0+2*TH}"/><line x1="150" y1="{T0+TH}" x2="{X0}" y2="{T0+TH}"/>')
    a('</g>')
    a(f'<g {g} stroke-width="2.2"><rect x="0" y="{BASE}" width="{XR}" height="{T0+2*TH-BASE}"/><line x1="0" y1="{R0}" x2="{XR}" y2="{R0}"/><line x1="0" y1="{T0}" x2="{XR}" y2="{T0}"/><line x1="{X0}" y1="{BASE}" x2="{X0}" y2="{T0+2*TH}"/></g>')
    # header-left labels
    a(f'<text x="318" y="262" text-anchor="end" font-size="15">Process/design</text><text x="318" y="281" text-anchor="end" font-size="15">requirements</text>')
    a(f'<text x="10" y="{R0-30}" font-size="15">Customer</text><text x="10" y="{R0-11}" font-size="15">wants</text>')
    a(f'<rect x="168" y="{R0-24}" width="100" height="24" fill="#fff" stroke="{ink}" stroke-width="1"/><text x="218" y="{R0-7}" text-anchor="middle" font-size="14">Importance</text>')
    # direction row + column names
    sym = {"down": "↓", "up": "↑", "0": "0"}
    for c in range(NC):
        cx = X0 + CW * (c + 0.5)
        a(f'<text x="{cx}" y="{BASE+24}" text-anchor="middle" font-size="18" font-weight="700">{sym[DIRECTION[c]]}</text>')
        a(f'<text transform="translate({cx+5},{R0-8}) rotate(-90)" font-size="15">{HOWS[c]}</text>')
    # whats
    a(f'<text transform="translate(19,{(R0+T0)/2}) rotate(-90)" text-anchor="middle" font-size="15">High yield/low cost</text>')
    for label, r0, r1 in (("Superior adhesion", 0, 3), ("Uniform line width", 3, 9), ("No opens", 9, 10)):
        cy = (RY[r0] + RY[r1]) / 2
        if label == "Uniform line width":
            a(f'<text transform="translate(50,{cy}) rotate(-90)" text-anchor="middle" font-size="14">{label}</text>')
        else:
            w1, w2 = label.split(" ")
            a(f'<text transform="translate(42,{cy}) rotate(-90)" text-anchor="middle" font-size="13">{w1}</text><text transform="translate(56,{cy}) rotate(-90)" text-anchor="middle" font-size="13">{w2}</text>')
    for r, (_, what, imp, rel) in enumerate(WHATS):
        cy = (RY[r] + RY[r + 1]) / 2
        a(f'<text x="175" y="{cy+6}" text-anchor="middle" font-size="17">{what}</text><text x="309" y="{cy+6}" text-anchor="middle" font-size="17" font-weight="700">{imp}</text>')
        for c, s in rel.items():
            cx = X0 + CW * (c + 0.5)
            if s == W:
                a(f'<path d="M{cx},{cy-9} L{cx+9.5},{cy+7} L{cx-9.5},{cy+7} z" {g} stroke-width="1.5"><title>weak relationship</title></path>')
            else:
                a(f'<circle cx="{cx}" cy="{cy}" r="8" {g} stroke-width="1.5"><title>{"very strong" if s == V else "strong"} relationship</title></circle>')
                if s == V:
                    a(f'<circle cx="{cx}" cy="{cy}" r="2.6"/>')
    # technical importance
    a(f'<text x="75" y="{T0+26}" text-anchor="middle" font-size="16">Technical</text><text x="75" y="{T0+46}" text-anchor="middle" font-size="16">importance</text>')
    for k, (lab, vals) in enumerate((("Importance (abs)", IMPORTANCE_ABS), ("Importance (rel)", IMPORTANCE_REL))):
        y = T0 + TH * k + 21
        a(f'<text x="240" y="{y}" text-anchor="middle" font-size="16">{lab}</text>')
        for c, v in enumerate(vals):
            if v is not None:
                a(f'<text x="{X0+CW*(c+0.5)}" y="{y}" text-anchor="middle" font-size="16">{v}</text>')
    # the 2025 slide's own labels
    red = 'fill="var(--red)" font-weight="700"'
    a(f'<text transform="translate(-14,{(R0+T0)/2}) rotate(-90)" text-anchor="middle" font-size="26" font-style="italic" {red}>Whats</text>')
    a(f'<text transform="translate(806,{BASE+DIR_H+HDR_H/2}) rotate(-90)" text-anchor="middle" font-size="26" {red}>Hows</text>')
    if annotated:
        def note(x, y, lines, color=None, size=24):
            f = f'fill="var(--red)"' if color else ""
            for k, ln in enumerate(lines):
                a(f'<text x="{x}" y="{y+k*(size+4)}" font-size="{size}" {f}>{ln}</text>')
        def arrow(x1, y1, x2, y2, color=None):
            st = "var(--red)" if color else ink
            a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{st}" stroke-width="{2.4 if color else 1.4}" marker-end="url(#{uid}-{"ar" if color else "ak"})"/>')
        note(40, 132, ["Two-way", "interactions"]);                       arrow(172, 150, 452, 168)
        note(850, 40, ["There is a", "preferred value"]);                 arrow(846, 62, 716, 236)
        note(850, 150, ["Lower values are", "better"]);                   arrow(846, 152, 762, 240)
        note(850, 240, ["Larger values are", "better"]);                  arrow(846, 236, 632, 231)
        cy = lambda r: (RY[r] + RY[r + 1]) / 2
        cx = lambda c: X0 + CW * (c + 0.5)
        note(850, cy(1) - 2, ["Weak", "Relationship"], "r", 27);          arrow(846, cy(1) + 2, cx(7) + 13, cy(1), "r")
        note(850, cy(5) - 12, ["Strong", "Relationship"], "r", 27);       arrow(846, cy(5) - 6, cx(5) + 12, cy(5), "r")
        note(850, cy(8) - 6, ["Very Strong", "Relationship"], "r", 27);   arrow(846, cy(8) + 2, cx(8) + 12, cy(8), "r")
        note(-30, 40, ["Importance scores"], "r", 27);                    arrow(120, 52, 306, R0 + 6, "r")
    a('</svg>')
    return "\n".join(o)


if __name__ == "__main__":
    out = sys.argv[1]
    print("technical importance reproduced:", check())
    open(os.path.join(out, "qfd_house.svg"), "w", encoding="utf-8").write(svg(False, "hq1"))
    open(os.path.join(out, "qfd_house_annotated.svg"), "w", encoding="utf-8").write(svg(True, "hq2"))
    print("wrote qfd_house.svg and qfd_house_annotated.svg")

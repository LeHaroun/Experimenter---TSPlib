"""Render a bar chart (SVG) of the improvement achieved by each experiment.

Uses only the Python standard library.

Usage:
    python tools/plot_results.py results/sample-results.csv results/sample-improvement.svg

Input CSV columns (header required):
    experiment,instance,cities,ants,alpha,beta,rho,Q,max_time,time,best_initial,best,improvement_pct
This is the Excel result sheet (columns A-M) exported as CSV.
"""
import csv
import sys
from xml.sax.saxutils import escape

WIDTH, HEIGHT = 760, 420
MARGIN_L, MARGIN_R, MARGIN_T, MARGIN_B = 70, 20, 50, 90


def render(rows, title):
    values = [float(r["improvement_pct"]) for r in rows]
    top = max(max(values), 1.0)
    plot_w = WIDTH - MARGIN_L - MARGIN_R
    plot_h = HEIGHT - MARGIN_T - MARGIN_B
    slot = plot_w / len(rows)
    bar_w = slot * 0.6

    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" '
        'font-family="sans-serif" font-size="12">' % (WIDTH, HEIGHT),
        '<rect width="100%" height="100%" fill="white"/>',
        '<text x="%d" y="28" font-size="16" font-weight="bold">%s</text>'
        % (MARGIN_L, escape(title)),
    ]

    for i in range(6):
        v = top * i / 5
        y = MARGIN_T + plot_h - plot_h * i / 5
        out.append('<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" stroke="#ddd"/>'
                   % (MARGIN_L, y, WIDTH - MARGIN_R, y))
        out.append('<text x="%d" y="%.1f" text-anchor="end">%.0f%%</text>'
                   % (MARGIN_L - 6, y + 4, v))

    for i, (row, v) in enumerate(zip(rows, values)):
        h = plot_h * v / top
        x = MARGIN_L + slot * i + (slot - bar_w) / 2
        y = MARGIN_T + plot_h - h
        out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#3b7dd8"/>'
                   % (x, y, bar_w, h))
        out.append('<text x="%.1f" y="%.1f" text-anchor="middle">%.1f%%</text>'
                   % (x + bar_w / 2, y - 4, v))
        label = "Exp. " + escape(row["experiment"])
        cx, cy = x + bar_w / 2, MARGIN_T + plot_h + 18
        out.append('<text x="%.1f" y="%.1f" text-anchor="middle">%s</text>' % (cx, cy, label))

    out.append('<text x="14" y="%d" transform="rotate(-90 14 %d)" text-anchor="middle">'
               'Improvement over initial tour (%%)</text>'
               % (MARGIN_T + plot_h / 2, MARGIN_T + plot_h / 2))
    out.append('</svg>')
    return "\n".join(out)


def main(argv):
    if len(argv) != 3:
        print(__doc__)
        return 1
    with open(argv[1], newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        print("No rows found in", argv[1])
        return 1
    with open(argv[2], "w") as f:
        f.write(render(rows, "ACO improvement per experiment"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

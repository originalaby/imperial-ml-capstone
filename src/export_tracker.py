"""
Export the tracker spreadsheet to docs/tracker.md, so GitHub shows every week's
queries, predictions, results and reasoning, and the changes between versions.

The spreadsheet stays the single source: edit it, save it in Excel (so the formulas
are recalculated), then run from the repository root:
    python src/export_tracker.py
"""
from pathlib import Path
from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]
XLSX = ROOT / "tracker" / "capstone_bo_tracker.xlsx"
OUT = ROOT / "docs" / "tracker.md"


def fmt(v):
    """Readable numbers: blanks stay blank, tiny or huge values use powers of ten."""
    if v is None or v == "":
        return ""
    if isinstance(v, str):
        return v
    if v == 0:
        return "0"
    a = abs(v)
    if a < 1e-3 or a >= 1e5:
        return f"{v:.3g}"
    if a >= 100:
        return f"{v:,.1f}"
    return f"{v:.4g}"


def week_sheets(wb):
    for name in wb.sheetnames:
        if name.startswith("Week "):
            yield int(name.split()[1]), wb[name]


def read_week(week, ws):
    head = [c.value for c in ws[1]]
    col = {h: i for i, h in enumerate(head) if h}

    def get(row, *names):
        for n in names:
            if n in col:
                return row[col[n]]
        return None

    rows = []
    for r in ws.iter_rows(min_row=2, max_row=9, values_only=True):
        if r[0] is None:
            continue
        rows.append(dict(
            fn=int(r[0]),
            query=get(r, f"Week {week} query"),
            mode=get(r, "Mode"),
            pred=get(r, "Predicted"), low=get(r, "Predicted low"), high=get(r, "Predicted high"),
            actual=get(r, "Actual (fill in)", "Actual"),
            vs=get(r, "Vs prediction"),
            new_best=get(r, "New best?"),
            best_after=get(r, f"Best after week {week}"),
            why=get(r, "Reasoning", "What it taught us"),
        ))
    return rows


def main():
    wb = load_workbook(XLSX, data_only=True)   # cached formula results, as last saved
    weeks = [(w, read_week(w, ws)) for w, ws in week_sheets(wb)]

    lines = ["# Query tracker", "",
             "Every weekly query with its prediction, result and reasoning. "
             "Generated from `tracker/capstone_bo_tracker.xlsx` by `src/export_tracker.py`; edit the spreadsheet, not this file.",
             "", "## Best value after each week", "",
             "| Function | " + " | ".join(f"W{w}" for w, _ in weeks) + " |",
             "|---|" + "---|" * len(weeks)]
    for fn in range(1, 9):
        cells = []
        for _, rows in weeks:
            r = next((x for x in rows if x["fn"] == fn), None)
            done = r and r["actual"] not in (None, "")
            cells.append(fmt(r["best_after"]) if done else "")
        lines.append(f"| {fn} | " + " | ".join(cells) + " |")

    lines += ["", "## How well the predictions held up", "",
              "| Week | Results within predicted range | New bests |", "|---|---|---|"]
    for w, rows in weeks:
        judged = [r for r in rows if r["vs"] in ("Within", "Above", "Below")]
        within = sum(r["vs"] == "Within" for r in judged)
        bests = sum(r["new_best"] == "Yes" for r in rows)
        if any(r["actual"] not in (None, "") for r in rows):
            lines.append(f"| {w} | {within} of {len(judged)} | {bests} |" if judged else f"| {w} | n/a | {bests} |")

    for w, rows in reversed(weeks):          # newest week first
        lines += ["", f"## Week {w}", "",
                  "| Fn | Mode | Query | Predicted (range) | Actual | Vs prediction | New best? |",
                  "|---|---|---|---|---|---|---|"]
        for r in rows:
            pred = fmt(r["pred"])
            if r["low"] is not None and r["high"] is not None:
                pred += f" ({fmt(r['low'])} to {fmt(r['high'])})"
            lines.append(f"| {r['fn']} | {r['mode'] or ''} | `{r['query']}` | {pred or 'n/a'} | "
                         f"{fmt(r['actual']) or 'pending'} | {r['vs'] or ''} | {r['new_best'] or ''} |")
        lines += ["", "**Reasoning**", ""]
        for r in rows:
            lines.append(f"- **Function {r['fn']}.** {r['why']}")

    OUT.write_text("\n".join(lines) + "\n")
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()

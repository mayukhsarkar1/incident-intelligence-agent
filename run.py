import html, json, sys
from pathlib import Path
from shp.agent import investigate

import os
env = Path(__file__).with_name(".env")
if env.exists():
    for line in env.read_text().splitlines():
        if "=" in line and not line.startswith("#"):
            k, v = line.split("=", 1)
            os.environ[k.strip()] = v.strip()

def change(f):
    c = f.get("proposed_change")
    if isinstance(c, dict):
        return f"{html.escape(str(c.get('file')))}<pre>{html.escape(str(c.get('edit')))}</pre>"
    return html.escape(str(c or f["action"]))

def render(p):
    e = lambda x: html.escape(str(x))
    r, f = p["rca"], p["recommendation"]
    ev = "".join(f"<details><summary>{i} · {e(v['source'])}</summary><pre>{e(v['data'])}</pre></details>" for i, v in p["evidence"].items())
    return (f"<meta charset=utf-8><body style='font:16px system-ui;max-width:760px;margin:2em auto'>"
            f"<h1>{e(p['incident'])} · {p['severity']}</h1><p><b>What:</b> {e(r['what'])}<p><b>Where:</b> {e(r['where'])}"
            f"<p><b>Why:</b> {e(r['why'])}<p><b>Confidence:</b> {e(r['confidence'])} (cites {e(', '.join(r['evidence']))})"
            f"<p><b>Change ({f['status']}):</b> {change(f)}"
            f"<p><b>Risk:</b> {e(f['risk'])}<p><b>Impacted:</b> {e(f['impacted'])}<p><b>Validate:</b> {e(f['validation'])}"
            f"<p><b>Rollback:</b> {e(f['rollback'])}<p><b>Missing:</b> {e(p['missing_evidence'])}"
            f"<p><b>Suspicious text in:</b> {e(p['injection_flags'])}<p><b>Decision:</b> {p['approval']}<h2>Evidence</h2>{ev}")

if __name__ == "__main__":
    pkg = investigate(sys.argv[1])
    out = Path("output") / pkg["incident"]
    out.mkdir(parents=True, exist_ok=True)
    rounds = []
    while sys.stdin.isatty():
        r = pkg["rca"]
        a = input(f"{r['why']}\n[a]pprove / [r]eject / [m]ore investigation: ").strip().lower()
        pkg["approval"] = {"a": "APPROVED", "r": "REJECTED", "m": "MORE_INVESTIGATION"}.get(a, "PENDING")
        if a != "m" or len(rounds) >= 2:
            break
        note = input("What should the agent check? ").strip() or "Re-examine the evidence and test another cause."
        rounds.append({"request": note, "previous_rca": r, "previous_trace": pkg["trace"]})
        pkg = investigate(sys.argv[1], f"{note} (Previous answer: {r['why']})")
    pkg["review_rounds"] = rounds
    (out / "package.json").write_text(json.dumps(pkg, indent=2))
    (out / "package.html").write_text(render(pkg))
    print(out, pkg["failure_class"], pkg["rca"]["where"], pkg["rca"]["confidence"])

"""Run every incident folder and save packages, reasoning traces and usage totals to submission/."""
import json, os, time
from pathlib import Path
from run import render            # importing run also loads .env
import shp.agent as agent

calls = {"model": 0, "tokens": 0, "failed": 0}
real_ask = agent.ask

def counted(prompt):
    res = real_ask(prompt)
    if res:
        calls["model"] += 1
        calls["tokens"] += res[1].get("totalTokenCount", 0)
    else:
        calls["failed"] += 1
    return res

agent.ask = counted
folders = sorted(d for root in ("incidents", "evals") for d in Path(root).glob("*") if (d / "alert.json").is_file())
rows = []
for folder in folders:
    before, start = dict(calls), time.time()
    pkg = agent.investigate(str(folder))
    out = Path("submission") / pkg["incident"]
    out.mkdir(parents=True, exist_ok=True)
    (out / "package.json").write_text(json.dumps(pkg, indent=2))
    (out / "package.html").write_text(render(pkg))
    (out / "trace.json").write_text(json.dumps(pkg["trace"], indent=2))
    tools = sum(1 for t in pkg["trace"] if t.get("step") and t.get("tool") != "finish")
    rows.append([pkg["incident"], pkg["mode"], tools, calls["model"] - before["model"],
                 calls["tokens"] - before["tokens"], calls["failed"] - before["failed"], round(time.time() - start)])
    print(rows[-1], flush=True)

head = ["Incident", "Mode", "Tool calls", "Model calls", "Tokens", "Failed calls", "Seconds"]
total = ["Total", "", *(sum(r[i] for r in rows) for i in range(2, 7))]
table = "\n".join("| " + " | ".join(map(str, r)) + " |" for r in [head, ["---"] * 7, *rows, total])
Path("submission/USAGE.md").write_text(
    f"# Usage declaration\n\nModel: {os.getenv('SHP_MODEL', 'none')} (Google Gemini API). "
    "Temperature 0, seed 7. Masked evidence is sent to this service.\n"
    "Libraries: Python standard library. Development assistance: Claude (Anthropic).\n"
    "Tool calls are those the model chose. Initial file reads are in each trace.\n\n" + table + "\n")
print(f"Saved {len(rows)} incidents to submission/")

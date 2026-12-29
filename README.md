# Incident Intelligence Agent (team FedUpFish)

SHAASTRA 2027 Self-Healing Platform. The agent takes an abnormal signal, investigates it with read-only tools, and hands an evidence-backed approval package to a human. It never applies a change.

## Setup
Needs Python 3.10+ and no extra packages. Create `.env` in this folder (it is ignored by Git):

```
GEMINI_API_KEY=your-key
SHP_MODEL=gemini-3.5-flash-lite
```

## Run

```
python3 run.py incidents/demo
```

Choose approve, reject or more investigation (up to two extra rounds). Results go to `output/<incident>/`.
Without a key, a simple keyword baseline runs instead and the package shows `mode: rules`.

## Incident folder

| File | Content |
| --- | --- |
| `alert.json` | `id`, `title`, `component`, `sla_breached` |
| `logs.jsonl` | one object per line: `ts`, `level`, `component`, `message` |
| `changes.json` | list of `ts`, `component`, `file`, `message` |
| `topology.json` | component to list of upstream components |
| `repo/` | optional copy of the code and configuration |

## Test and submission files

```
python3 test_loop.py   # safety and loop checks, scripted model
python3 eval.py        # 12 synthetic incidents, scored
python3 collect.py     # packages, traces and usage into submission/
```

`collect.py` covers the folders in `incidents/` and `evals/`.

## Where things are
- `shp/` agent, loop, tools and model client
- `playbooks/` one JSON file per failure class; add a file to add a class
- `submission/` approval packages, reasoning traces, `USAGE.md`
- `docs/` design document

## Limits
Reads files only (no live GCP or Git connection), one alert per run, pattern-based masking and injection detection. Test incidents are synthetic and written by the team.

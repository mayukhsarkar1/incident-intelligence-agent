# Self-Healing Platform
Run (Python 3.10+, no packages): `python run.py incidents/demo`
Optional model: set `GEMINI_API_KEY` and `SHP_MODEL`. Without them a rules baseline runs.
Outputs: `output/<id>/package.json` (includes trace and usage) and `package.html`.
New failure class: add one JSON file to `playbooks/`.
Safety: tools only read; the only writes are reports in `output/`. Masking and injection detection are pattern-based, so incomplete.

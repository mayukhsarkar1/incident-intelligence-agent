from pathlib import Path
edits = {
 "shp/loop.py": [("args {why, where,", "args {failure_class (a playbook class), why, where (component name, not a file),")],
 "shp/agent.py": [('        missing = out.get("missing", [])\n',
'''        missing = out.get("missing", [])
        best = next((x for x in books if x["class"] == out.get("failure_class")), best)
        fix.update(action=best["action"] if rca["confidence"] != "low" else "escalate")
''')],
}
new = {}
for name, pairs in edits.items():
    s = Path(name).read_text()
    for a, b in pairs:
        assert a in s, f"{name} differs, nothing changed"
        s = s.replace(a, b, 1)
    new[name] = s
for name, s in new.items():
    Path(name).write_text(s)
print("patched")

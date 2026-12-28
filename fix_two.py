import json
from pathlib import Path
p = Path("shp/loop.py"); s = p.read_text()
a = 'def agent_loop(b, ask, alert, playbooks):\n'
c = 'name, args = out.get("tool"), out.get("args") or {}\n'
assert a in s and c in s, "loop.py differs, nothing changed"
s = s.replace(a, '''def as_dict(x):
    """Models sometimes wrap their JSON in a list, or return another type."""
    if isinstance(x, list) and x: x = x[0]
    return x if isinstance(x, dict) else {}

''' + a + '''    raw = ask
    def ask(prompt):
        r = raw(prompt)
        return (as_dict(r[0]), r[1]) if r else None
''', 1)
s = s.replace(c, c + '        args = as_dict(args)\n', 1)
s = s.replace('args.get("causal_chain", []) if c.get(', 'args.get("causal_chain", []) if isinstance(c, dict) and c.get(', 1)
p.write_text(s)
desc = {"schema": "A column, type or data contract changed between producer and consumer",
 "sql": "Query or transformation logic is wrong: joins, filters, aggregations, casts, even without an error",
 "code_defect": "A bug in application or framework code, typically an exception or traceback",
 "auth": "Authentication, permissions or connectivity",
 "api_dependency": "External API failure, rate limit or dependency problem",
 "data_quality": "Source data is unexpected while code and schema are unchanged",
 "infra_config": "Resources, quotas or infrastructure settings are wrong",
 "gcp_service": "The cloud service itself is degraded",
 "pipeline": "A job or consumer stalled or failed to run",
 "unknown": "Nothing else fits"}
for name, text in desc.items():
    f = Path("playbooks") / f"{name}.json"
    d = json.loads(f.read_text()); d["description"] = text
    f.write_text(json.dumps(d))
print("patched")

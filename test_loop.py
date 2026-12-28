import shp.agent as A

def fake(prompt):
    if "string keys risk" in prompt: return {"risk": "specific risk"}, {}
    if "supported:[" in prompt: return {"supported": [0]}, {}
    n = int(prompt.split("Steps left: ")[1].split("\n")[0])
    plan = {10: ("search_logs", {"component": "transform"}), 9: ("get_changes", {}),
            8: ("delete_table", {}), 7: ("read_file", {"path": "../alert.json"}),
            6: ("read_file", {"path": "ingest/schema.yaml"})}
    if n in plan: return {"tool": plan[n][0], "args": plan[n][1]}, {"totalTokenCount": 1}
    return {"tool": "finish", "args": {"why": "column renamed", "where": "transform", "confidence": "high",
            "causal_chain": [{"claim": "rename", "evidence": ["E5"]}, {"claim": "made up", "evidence": ["E99"]}]}}, {}

A.ask = fake
p = A.investigate("incidents/demo")
assert p["rca"]["confidence"] == "low" and p["rca"]["evidence"] == ["E5"]
assert [t for t in p["trace"] if t.get("tool") == "delete_table"][0]["returned"] == ["error"]
assert [t for t in p["trace"] if t.get("args") == {"path": "../alert.json"}][0]["returned"] == []
assert p["recommendation"]["risk"] == "specific risk"
print("loop tests passed")

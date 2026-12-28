"""Read-only evidence tools. No write method exists by design."""
import json, re
from pathlib import Path

SECRET = re.compile(r"""(?i)((?:password|passwd|token|secret|api[_-]?key)\s*[=:]\s*|bearer\s+)[^\s"',}\\]+""")
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
INJECT = re.compile(r"(?i)ignore (all |any )?(previous|prior|above)|you are now|system prompt|mark .{0,20}approved")

def mask(s):
    return EMAIL.sub("[EMAIL]", SECRET.sub(r"\1[MASKED]", s))

class Bundle:
    def __init__(self, path):
        self.path, self.ledger, self.trace, self.flags = Path(path), {}, [], []

    def read(self, name):
        f = self.path / name
        rows = []
        if f.exists():
            text = f.read_text()
            data = [json.loads(l) for l in text.splitlines() if l.strip()] if name.endswith(".jsonl") else json.loads(text)
            for item in data if isinstance(data, list) else [data]:
                eid = f"E{len(self.ledger)+1}"
                clean = mask(json.dumps(item))
                self.ledger[eid] = {"source": name, "data": clean}
                if INJECT.search(clean):
                    self.flags.append(eid)
                rows.append((eid, json.loads(clean)))
        self.trace.append({"tool": "read", "arg": name, "returned": [e for e, _ in rows]})
        return rows

def _add(self, source, text):
    eid = f"E{len(self.ledger)+1}"
    self.ledger[eid] = {"source": source, "data": mask(text)}
    if INJECT.search(text):
        self.flags.append(eid)
        return []
    return [(eid, self.ledger[eid])]

def read_repo(self, rel):
    root = (self.path / "repo").resolve()
    f = (root / rel).resolve()
    if not f.is_relative_to(root) or not f.is_file():
        return []
    return _add(self, f"repo/{rel}", f.read_text(errors="replace")[:4000])

def read_new(self, name):
    f = self.path / name
    return _add(self, name, f.read_text()[:4000]) if f.is_file() else []

Bundle.read_repo, Bundle.read_new = read_repo, read_new

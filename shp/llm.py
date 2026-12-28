import json, os, urllib.request

import time, urllib.error

def open_retry(req, timeout):
    for wait in (5, 15, 30):
        try:
            return urllib.request.urlopen(req, timeout=timeout)
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 503):
                raise
            print(f"Model busy ({e.code}), retrying in {wait}s")
            time.sleep(wait)
    return urllib.request.urlopen(req, timeout=timeout)

def ask(prompt):
    """Gemini call. Returns None without a key or on failure, so the rules path runs."""
    key = os.getenv("GEMINI_API_KEY")
    model = os.getenv("SHP_MODEL")
    if not key or not model:
        return None
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": 0, "seed": 7, "responseMimeType": "application/json"}}
    req = urllib.request.Request(url, json.dumps(body).encode(),
                                 {"Content-Type": "application/json", "x-goog-api-key": key})
    try:
        with open_retry(req, timeout=180) as r:
            out = json.load(r)
        return json.JSONDecoder().raw_decode(out["candidates"][0]["content"]["parts"][0]["text"].strip())[0], out.get("usageMetadata", {})
    except Exception as e:
        print("LLM unavailable:", type(e).__name__, getattr(e, "code", ""), e.read().decode()[:400] if hasattr(e, "read") else e)
        return None

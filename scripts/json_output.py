"""
json_output.py

Shows three ways to get structured data from a local model:
  1. plain prompt          ("reply in JSON")
  2. JSON mode             (format="json")
  3. JSON schema           (format=<schema>)

Usage:
    python3 scripts/json_output.py            # uses phi4-mini
    python3 scripts/json_output.py llama3.2:3b
"""

import json
import sys
import urllib.request

MODEL = sys.argv[1] if len(sys.argv) > 1 else "phi4-mini"
TEXT = "The course Web Development (5 credits) is taught by Anna Virtanen."

SCHEMA = {
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "credits": {"type": "integer"},
        "teacher": {"type": "string"},
    },
    "required": ["name", "credits", "teacher"],
}


def ask(prompt, fmt=None):
    body = {"model": MODEL, "prompt": prompt, "stream": False, "options": {"temperature": 0}}
    if fmt is not None:
        body["format"] = fmt
    req = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())["response"]


def show(title, raw):
    print(f"\n=== {title} ===")
    print("Raw output:", repr(raw[:200]))
    try:
        data = json.loads(raw)
        print("json.loads: OK ->", data)
        print("type of credits:", type(data.get("credits")).__name__)
    except json.JSONDecodeError as e:
        print("json.loads: FAILED ->", e)


prompt = f"Extract the course info and reply in JSON with keys name, credits, teacher.\nText: {TEXT}"
show("1. Plain prompt", ask(prompt))
show("2. JSON mode (format='json')", ask(prompt, "json"))
show("3. JSON schema", ask(f"Extract the course info.\nText: {TEXT}", SCHEMA))

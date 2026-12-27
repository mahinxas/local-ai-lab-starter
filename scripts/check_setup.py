"""
check_setup.py

Checks that Ollama is running, lists the models you have pulled,
and runs one short timed test on each model so you can record
speed (tokens per second) in your Day 1 notes.

Uses only the Python standard library. Run it with:

    python3 scripts/check_setup.py

Optional: test only some models

    python3 scripts/check_setup.py llama3.2:3b gemma3:4b
"""

import json
import platform
import subprocess
import sys
import time
import urllib.error
import urllib.request

OLLAMA_URL = "http://localhost:11434"
TEST_PROMPT = (
    "Explain in three short sentences what a Python list is, "
    "for a first year IT student."
)


def system_info():
    info = {
        "os": f"{platform.system()} {platform.mac_ver()[0] or platform.release()}",
        "machine": platform.machine(),
        "python": platform.python_version(),
    }
    if platform.system() == "Darwin":
        try:
            mem = int(subprocess.check_output(["sysctl", "-n", "hw.memsize"]).strip())
            info["ram_gb"] = round(mem / 1024**3)
            info["cpu"] = subprocess.check_output(
                ["sysctl", "-n", "machdep.cpu.brand_string"]
            ).decode().strip()
        except Exception:
            pass
    return info


def get(path):
    with urllib.request.urlopen(OLLAMA_URL + path, timeout=5) as r:
        return json.loads(r.read())


def post(path, payload, timeout=300):
    data = json.dumps(payload).encode()
    req = urllib.request.Request(
        OLLAMA_URL + path, data=data, headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def main():
    print("=== System ===")
    for k, v in system_info().items():
        print(f"{k:>8}: {v}")

    print("\n=== Ollama ===")
    try:
        version = get("/api/version").get("version", "?")
        print(f"Ollama is running, version {version}")
    except urllib.error.URLError:
        print("Ollama is NOT running.")
        print("Start the Ollama app, or run `ollama serve` in another terminal, then try again.")
        sys.exit(1)

    models = get("/api/tags").get("models", [])
    if not models:
        print("No models pulled yet. Try: ollama pull llama3.2:3b")
        sys.exit(1)

    print("\nModels on this machine:")
    for m in models:
        size_gb = m.get("size", 0) / 1024**3
        print(f"  {m['name']:<28} {size_gb:5.1f} GB")

    wanted = sys.argv[1:] or [m["name"] for m in models]

    print("\n=== Quick speed test ===")
    print(f'Prompt: "{TEST_PROMPT}"\n')
    rows = []
    for name in wanted:
        print(f"Running {name} ...", flush=True)
        start = time.time()
        try:
            r = post("/api/generate", {"model": name, "prompt": TEST_PROMPT, "stream": False})
        except Exception as e:
            print(f"  failed: {e}\n")
            rows.append((name, "failed", "", ""))
            continue
        total = time.time() - start
        tokens = r.get("eval_count", 0)
        eval_s = r.get("eval_duration", 0) / 1e9
        load_s = r.get("load_duration", 0) / 1e9
        tps = tokens / eval_s if eval_s else 0
        print(f"  load {load_s:.1f}s | total {total:.1f}s | {tps:.1f} tokens/s")
        print("  answer:", r.get("response", "").strip().replace("\n", " ")[:300], "\n")
        rows.append((name, f"{tps:.1f}", f"{load_s:.1f}", f"{total:.1f}"))

    print("=== Copy this table into notes/day1-log.md ===\n")
    print("| Model | Tokens/s | Load time (s) | Total time (s) |")
    print("|---|---|---|---|")
    for row in rows:
        print("| " + " | ".join(row) + " |")


if __name__ == "__main__":
    main()

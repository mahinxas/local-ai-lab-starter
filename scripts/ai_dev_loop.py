"""
ai_dev_loop.py

A small, real example of an AI assisted development workflow with a LOCAL model:

    1. Define the task (a clear spec written by a human)
    2. Plan     (the model proposes steps)
    3. Code     (the model writes the function)
    4. Test     (acceptance tests written by a human are run for real)
    5. Iterate  (if tests fail, the error goes back to the model, up to 4 rounds)

Everything is logged to results/ai_dev_loop_<model>.md so the process can be reviewed.

Usage:
    python3 scripts/ai_dev_loop.py qwen3:4b
"""

import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.request

OLLAMA_URL = "http://localhost:11434"
HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS = os.path.join(HERE, "..", "results")
MAX_ROUNDS = 4

TASK = """Write a Python function pick_model(ram_gb, models).

Spec:
- models is a list of dicts like {"name": "llama3.2:3b", "size_gb": 2.0, "quality": 3}
- A model fits if its size_gb is at most half of ram_gb (the other half is left for the system and apps).
- Return the name of the fitting model with the highest quality.
- If two fitting models have the same quality, return the smaller one (lower size_gb).
- If no model fits, return None.
- If ram_gb is 0 or negative, raise ValueError.
- Use only the Python standard library."""

# Acceptance tests written by a human. The model never sees this code,
# only the error message when a test fails.
TESTS = r'''
M = [
    {"name": "llama3.2:3b", "size_gb": 2.0, "quality": 3},
    {"name": "gemma3:4b",   "size_gb": 3.4, "quality": 4},
    {"name": "qwen3:4b",    "size_gb": 2.5, "quality": 4},
    {"name": "llama3.1:8b", "size_gb": 4.9, "quality": 5},
]
def check(got, expected, label):
    assert got == expected, f"{label}: expected {expected!r}, got {got!r}"

check(pick_model(8, M), "qwen3:4b", "8 GB: qwen3 and gemma3 both quality 4, qwen3 is smaller")
check(pick_model(16, M), "llama3.1:8b", "16 GB: everything fits, highest quality wins")
check(pick_model(4, M), "llama3.2:3b", "4 GB: only llama3.2 fits (2.0 <= 2.0)")
check(pick_model(3, M), None, "3 GB: nothing fits")
check(pick_model(8, []), None, "empty model list")
try:
    pick_model(0, M)
    raise AssertionError("ram_gb=0 should raise ValueError")
except ValueError:
    pass
try:
    pick_model(-4, M)
    raise AssertionError("ram_gb=-4 should raise ValueError")
except ValueError:
    pass
print("ALL_TESTS_PASSED")
'''


def ask(model, prompt):
    req = urllib.request.Request(
        OLLAMA_URL + "/api/generate",
        data=json.dumps({"model": model, "prompt": prompt, "stream": False,
                         "options": {"temperature": 0, "seed": 42}}).encode(),
        headers={"Content-Type": "application/json"},
    )
    start = time.time()
    with urllib.request.urlopen(req, timeout=600) as r:
        out = json.loads(r.read())
    text = re.sub(r"<think>.*?</think>", "", out.get("response", ""), flags=re.S).strip()
    return text, time.time() - start


def extract_code(text):
    blocks = re.findall(r"```(?:python)?\s*(.*?)```", text, re.S)
    return (blocks[0] if blocks else text).strip()


def run_tests(code):
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as f:
        f.write(code + "\n\n" + TESTS)
        path = f.name
    try:
        p = subprocess.run([sys.executable, "-I", path], capture_output=True, text=True, timeout=15)
        ok = "ALL_TESTS_PASSED" in p.stdout
        err = (p.stderr.strip().splitlines() or ["(no error output)"])[-1]
        return ok, err
    except subprocess.TimeoutExpired:
        return False, "Timed out after 15 seconds"
    finally:
        os.unlink(path)


def main():
    model = sys.argv[1] if len(sys.argv) > 1 else "qwen3:4b"
    os.makedirs(RESULTS, exist_ok=True)
    log = [f"# AI assisted development loop with `{model}`", "",
           "Workflow: define task, plan, code, test, iterate. Tests are written by a human and run for real.", "",
           "## 1. Task (written by a human)", "", "```", TASK, "```", ""]

    print(f"[{model}] planning ...", flush=True)
    plan, t = ask(model, TASK + "\n\nBefore writing code, list the steps you will take in at most 6 short bullet points. Do not write code yet.")
    log += ["## 2. Plan (from the model)", f"*{t:.1f} s*", "", plan, ""]

    prompt = (TASK + "\n\nYour plan:\n" + plan +
              "\n\nNow write the function. Return only the code in one Python code block.")
    passed = False
    for rnd in range(1, MAX_ROUNDS + 1):
        print(f"[{model}] round {rnd}: coding ...", flush=True)
        reply, t = ask(model, prompt)
        code = extract_code(reply)
        ok, err = run_tests(code)
        print(f"[{model}] round {rnd}: {'PASS' if ok else 'FAIL: ' + err}", flush=True)
        log += [f"## 3.{rnd} Code, round {rnd}", f"*{t:.1f} s*", "", "```python", code, "```", "",
                f"**Test result:** {'all tests passed' if ok else 'failed'}", ""]
        if not ok:
            log += ["```", err, "```", ""]
        if ok:
            passed = True
            break
        prompt = (TASK + "\n\nYour previous code:\n```python\n" + code + "\n```\n\n"
                  "Running the tests gave this error:\n" + err +
                  "\n\nFix the code. Return only the corrected code in one Python code block.")

    log += ["## 4. Outcome", "",
            f"**{'Passed' if passed else 'Did not pass'} after {rnd} round(s)** (maximum {MAX_ROUNDS}).", ""]
    path = os.path.join(RESULTS, f"ai_dev_loop_{model.replace(':', '_')}.md")
    with open(path, "w") as f:
        f.write("\n".join(log))
    print(f"[{model}] saved {path}")


if __name__ == "__main__":
    main()

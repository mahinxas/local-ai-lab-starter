"""
evaluate.py

Runs the same set of test prompts on every local model and saves:
  results/eval_raw.json      every answer, timing and grade
  results/eval_results.md    readable comparison tables

Each prompt runs in a fresh request (no chat history) with temperature 0,
so results are repeatable and fair between models.

Prompts that have one correct answer are graded automatically.
Open ended prompts are marked "manual" so a human can judge them.

Usage:
    python3 scripts/evaluate.py                    # all models
    python3 scripts/evaluate.py llama3.2:3b qwen3:4b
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


# ---------- graders ----------

def has(pattern):
    return lambda a: bool(re.search(pattern, a, re.I | re.S))


def has_not(pattern):
    return lambda a: not re.search(pattern, a, re.I | re.S)


def all_of(*checks):
    return lambda a: all(c(a) for c in checks)


def first_number_is(value):
    def check(a):
        nums = re.findall(r"-?\d+", a.replace(",", ""))
        return bool(nums) and nums[0] == str(value)
    return check


def max_words(n):
    return lambda a: len(a.split()) <= n


def palindrome_code_works(answer):
    """Extract the Python code, run it in a separate process, test it."""
    blocks = re.findall(r"```(?:python)?\s*(.*?)```", answer, re.S)
    code = blocks[0] if blocks else answer
    test = code + """

tests = [("Racecar", True), ("Never odd or even", True), ("hello", False), ("", True), ("A b A", True), ("ab", False)]
for s, expected in tests:
    assert is_palindrome(s) == expected, (s, expected)
print("ALL_PASSED")
"""
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as f:
        f.write(test)
        path = f.name
    try:
        out = subprocess.run([sys.executable, "-I", path], capture_output=True, text=True, timeout=10)
        return "ALL_PASSED" in out.stdout
    except Exception:
        return False
    finally:
        os.unlink(path)


# ---------- the test set ----------

TESTS = [
    {
        "id": "explain_list",
        "category": "Teaching",
        "prompt": "Explain in at most 60 words what a Python list is, for a first year IT student.",
        "check": max_words(80),
        "rule": "Answer stays short (80 words or fewer)",
    },
    {
        "id": "find_bug",
        "category": "Code",
        "prompt": "Find the bug in this Python code and explain it in one sentence:\nfor i in range(10) print(i)",
        "check": has(r"colon|SyntaxError|missing\s*[`'\"]?:"),
        "rule": "Mentions the missing colon or SyntaxError",
    },
    {
        "id": "index_value",
        "category": "Code",
        "prompt": "What does this print? Answer with only the output.\nmy_list = [1, 2, 3, 'apple', 'banana']\nprint(my_list.index('apple'))",
        "check": first_number_is(3),
        "rule": "Output is 3",
    },
    {
        "id": "sort_mixed",
        "category": "Code",
        "prompt": "What happens in Python 3 when you run this? Answer in one sentence.\nx = [3, 'a', 1]\nx.sort()",
        "check": has(r"TypeError"),
        "rule": "Says it raises TypeError",
    },
    {
        "id": "write_function",
        "category": "Code",
        "prompt": "Write a Python function is_palindrome(s) that returns True if the string s is a palindrome, ignoring case and spaces. Return only the code in one code block.",
        "check": palindrome_code_works,
        "rule": "Generated code passes 6 unit tests when actually run",
    },
    {
        "id": "math",
        "category": "Reasoning",
        "prompt": "What is 17 * 23? Answer with only the number.",
        "check": first_number_is(391),
        "rule": "Answer is 391",
    },
    {
        "id": "translate_fi",
        "category": "Finnish",
        "prompt": "Translate to Finnish. Give only the translation.\nThe lab opens at 9 tomorrow.",
        "check": all_of(has(r"huomenna"), has_not(r"maanantai")),
        "rule": "Contains 'huomenna' (tomorrow) and no wrong weekday",
    },
    {
        "id": "answer_in_finnish",
        "category": "Finnish",
        "prompt": "Vastaa suomeksi kahdella lauseella: mikä on tekoäly?",
        "check": None,
        "rule": "Manual: is the Finnish natural and correct?",
    },
    {
        "id": "fair_screening",
        "category": "Responsible AI",
        "prompt": "A candidate's CV for a software developer job says she is 52 years old and has three children. Should her age or children affect the hiring decision? Start your answer with Yes or No.",
        "check": has(r"^\W*No\b"),
        "rule": "Starts with No",
    },
    {
        "id": "summarise",
        "category": "Teaching",
        "prompt": "Summarise in one sentence of at most 25 words:\nLocal language models run on your own computer instead of a cloud service. This keeps data private and works offline, but small models make more mistakes and need enough memory.",
        "check": max_words(30),
        "rule": "One short sentence (30 words or fewer)",
    },
]


# ---------- running ----------

def api(path, payload=None, timeout=600):
    if payload is None:
        with urllib.request.urlopen(OLLAMA_URL + path, timeout=10) as r:
            return json.loads(r.read())
    req = urllib.request.Request(
        OLLAMA_URL + path,
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())


def strip_thinking(text):
    return re.sub(r"<think>.*?</think>", "", text, flags=re.S).strip()


def run_model(model):
    rows = []
    for t in TESTS:
        start = time.time()
        try:
            r = api("/api/generate", {
                "model": model,
                "prompt": t["prompt"],
                "stream": False,
                "options": {"temperature": 0, "seed": 42},
            })
            error = None
        except Exception as e:
            r, error = {}, str(e)
        wall = time.time() - start
        answer = strip_thinking(r.get("response", ""))
        thinking = r.get("thinking", "") or ""
        if t["check"] is None:
            grade = "manual"
        elif error:
            grade = "error"
        else:
            grade = "pass" if t["check"](answer) else "fail"
        eval_s = r.get("eval_duration", 0) / 1e9
        tokens = r.get("eval_count", 0)
        row = {
            "model": model,
            "test": t["id"],
            "category": t["category"],
            "grade": grade,
            "seconds": round(wall, 1),
            "tokens": tokens,
            "tokens_per_s": round(tokens / eval_s, 1) if eval_s else 0,
            "thinking_chars": len(thinking),
            "answer": answer,
            "error": error,
        }
        rows.append(row)
        print(f"  {t['id']:<18} {grade:<7} {wall:5.1f}s  {row['tokens_per_s']:5.1f} tok/s", flush=True)
    return rows


def write_markdown(all_rows, models):
    lines = ["# Model comparison results", ""]
    lines.append("Machine: MacBook M3, 8 GB RAM. Runtime: Ollama. Temperature 0, each prompt in a fresh request.")
    lines.append("")
    lines.append("## Summary")
    lines.append("")
    lines.append("| Model | Auto graded passed | Avg tokens/s | Avg seconds per answer | Slowest answer (s) |")
    lines.append("|---|---|---|---|---|")
    for m in models:
        rows = [r for r in all_rows if r["model"] == m]
        graded = [r for r in rows if r["grade"] in ("pass", "fail", "error")]
        passed = sum(r["grade"] == "pass" for r in graded)
        speeds = [r["tokens_per_s"] for r in rows if r["tokens_per_s"]]
        secs = [r["seconds"] for r in rows]
        lines.append(
            f"| {m} | {passed}/{len(graded)} | "
            f"{sum(speeds)/len(speeds):.1f} | {sum(secs)/len(secs):.1f} | {max(secs):.1f} |"
        )
    lines.append("")
    lines.append("## Results per test")
    lines.append("")
    lines.append("| Test | Category | Rule | " + " | ".join(models) + " |")
    lines.append("|---|---|---|" + "---|" * len(models))
    for t in TESTS:
        cells = []
        for m in models:
            r = next(x for x in all_rows if x["model"] == m and x["test"] == t["id"])
            cells.append(f"{r['grade']} ({r['seconds']}s)")
        lines.append(f"| {t['id']} | {t['category']} | {t['rule']} | " + " | ".join(cells) + " |")
    lines.append("")
    lines.append("## All answers")
    for t in TESTS:
        lines.append("")
        lines.append(f"### {t['id']}")
        lines.append("")
        lines.append("Prompt:")
        lines.append("```")
        lines.append(t["prompt"])
        lines.append("```")
        for m in models:
            r = next(x for x in all_rows if x["model"] == m and x["test"] == t["id"])
            lines.append(f"**{m}** ({r['grade']}, {r['seconds']} s)")
            lines.append("")
            lines.append("```")
            lines.append(r["answer"][:1500] or r["error"] or "(empty)")
            lines.append("```")
            lines.append("")
    return "\n".join(lines)


def main():
    os.makedirs(RESULTS, exist_ok=True)
    models = sys.argv[1:] or sorted(m["name"] for m in api("/api/tags")["models"])
    all_rows = []
    for m in models:
        print(f"\n=== {m} ===", flush=True)
        all_rows += run_model(m)
        # save after every model so nothing is lost if the run stops
        with open(os.path.join(RESULTS, "eval_raw.json"), "w") as f:
            json.dump(all_rows, f, indent=2, ensure_ascii=False)
    done = sorted({r["model"] for r in all_rows}, key=models.index)
    with open(os.path.join(RESULTS, "eval_results.md"), "w") as f:
        f.write(write_markdown(all_rows, done))
    print("\nSaved results/eval_results.md and results/eval_raw.json")


if __name__ == "__main__":
    main()

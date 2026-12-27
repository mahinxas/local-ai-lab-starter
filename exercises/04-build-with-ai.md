# Exercise 4: Build with an AI assistant

**Time:** 60 to 90 minutes
**You need:** Ollama with at least one model, Python 3
**You will learn:** a repeatable workflow for building software with AI help: define, plan, code, test, iterate.

The golden rule: **you write the tests, the AI writes the code.** Tests are how you know if the AI is right.

## Step 1: Define the task

Write a clear spec before asking the AI anything. A vague task gives vague code.

Your task: write a function `grade(points)` for a course:
* 0 to 49 points gives 0 (fail)
* 50 to 59 gives 1, 60 to 69 gives 2, 70 to 79 gives 3, 80 to 89 gives 4, 90 to 100 gives 5
* Points below 0 or above 100 raise `ValueError`

## Step 2: Write the tests yourself

Create `test_grade.py`:

```python
from grade import grade

def test_grade():
    assert grade(0) == 0
    assert grade(49) == 0
    assert grade(50) == 1
    assert grade(69) == 2
    assert grade(70) == 3
    assert grade(90) == 5
    assert grade(100) == 5

def test_invalid():
    for bad in (-1, 101):
        try:
            grade(bad)
            assert False, f"{bad} should raise ValueError"
        except ValueError:
            pass
```

## Step 3: Ask for a plan, not code

```bash
ollama run qwen3:4b
```
Paste your spec and add: `List the steps you will take. Do not write code yet.`

Read the plan. Is anything missing? Correct it before moving on.

## Step 4: Ask for the code

Ask: `Now write the function. Only the code.` Save it as `grade.py`.

## Step 5: Run your tests

```bash
pip install pytest
pytest test_grade.py
```

## Step 6: Iterate

If a test fails, copy the **error message** back to the model: `The tests failed with this error: ... Fix the code.` Repeat until all tests pass. Count how many rounds it took.

## Step 7: Reflect

1. How many rounds did it take?
2. Did the AI ever change something you did not ask for?
3. Would you have found the bug without your tests?

## See it automated

`scripts/ai_dev_loop.py` does this whole loop automatically and writes a log of every step. Run:

```bash
python3 scripts/ai_dev_loop.py qwen3:4b
```

Then open `results/ai_dev_loop_qwen3_4b.md` to see the plan, each version of the code and each test result.

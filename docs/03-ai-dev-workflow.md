# AI assisted development with a local model

A real, repeatable example of building software with an AI assistant that runs fully offline.

Script: [`scripts/ai_dev_loop.py`](../scripts/ai_dev_loop.py). Full logs of every run: `results/ai_dev_loop_*.md`.

## The workflow

```
 1. Define    A human writes a clear spec
 2. Plan      The model lists its steps before coding
 3. Code      The model writes the function
 4. Test      Human written acceptance tests are run for real
 5. Iterate   If a test fails, the error message goes back to the model (max 4 rounds)
```

The key rule: **the human writes the tests, the AI writes the code.** The model never sees the test code, only the error message when something fails. This is how you know the AI is right, rather than hoping.

## The task

```
Write a Python function pick_model(ram_gb, models).
- A model fits if its size_gb is at most half of ram_gb.
- Return the name of the fitting model with the highest quality.
- If two fitting models have the same quality, return the smaller one.
- If no model fits, return None.
- If ram_gb is 0 or negative, raise ValueError.
```

This is a small but real tool for the lab: given a laptop's RAM, which local model should a student use? Seven acceptance tests cover the normal case, ties, the boundary (2.0 GB on a 4 GB machine fits), empty input and invalid RAM.

## Results (MacBook M3, 8 GB RAM)

| Model | Plan time | Code time | Rounds | Result |
|---|---|---|---|---|
| llama3.2:3b | 4.9 s | 2.6 s | 1 | ✓ All 7 tests passed |
| phi4-mini | 8.0 s | 3.5 s | 1 | ✓ All 7 tests passed |
| qwen3:4b | 88.7 s | 58.7 s | 1 | ✓ All 7 tests passed |
| gemma3:4b | 23.2 s | 11 to 14 s per round | 4 | ✗ Failed every round |

## What happened with gemma3

Its code sorted the models like this:

```python
fitting_models.sort(key=lambda model: (model["quality"], model["size_gb"]), reverse=True)
```

`reverse=True` flips **both** keys, so when two models have the same quality it picks the **bigger** one, which breaks the tie rule. The test failed with a clear message:

```
AssertionError: 8 GB: qwen3 and gemma3 both quality 4, qwen3 is smaller: expected 'qwen3:4b', got 'gemma3:4b'
```

The model got this error three times and **returned the same code each time.** It never found the problem. A human reading the error and the sort line can see the fix in seconds:

```python
fitting_models.sort(key=lambda model: (-model["quality"], model["size_gb"]))
```

## Lessons for students

1. **A clear spec matters most.** With a precise spec and a plan step first, even a 3B model wrote correct code on the first try.
2. **Tests are not optional.** Without the tie test, gemma3's code would look correct and fail silently in real use.
3. **AI can get stuck.** Feeding the same error back does not guarantee a fix. After two failed rounds, read the code yourself, switch model, or give a more specific hint.
4. **Faster is not worse here.** llama3.2 finished the whole loop in 7.5 seconds. qwen3 took almost 2.5 minutes for the same result.
5. **Small models are good assistants, not replacements.** The developer still defines the task, writes the tests and makes the final call.

## Run it yourself

```bash
python3 scripts/ai_dev_loop.py phi4-mini
```

Change `TASK` and `TESTS` at the top of the script to try your own problem.

# Model comparison: which local model for which job?

Four small models were tested on the same 10 tasks on a MacBook M3 with 8 GB RAM.
Each prompt ran in a fresh request at temperature 0, so the results can be repeated.
Script: `scripts/evaluate.py`. Of the 10 tasks, 9 have one correct answer and are graded automatically. The 10th (answer a question in Finnish) has no single right answer and was judged by hand, so it appears in the Finnish quality column, not in the pass counts. Every answer: [`results/eval_results.md`](../results/eval_results.md).

## Results

| Model | Size | Auto graded tests passed | Avg tokens/s | Avg seconds per answer | Finnish quality (manual) |
|---|---|---|---|---|---|
| **qwen3:4b** | 2.5 GB | **9/9** | 26.7 | 54.9 | Acceptable |
| **phi4-mini** | 2.5 GB | 7/9 | 38.3 | **1.9** | Weak |
| gemma3:4b | 3.4 GB | 6/9 | 28.6 | 9.8 * | **Best, natural** |
| llama3.2:3b | 2.0 GB | 6/9 | **44.2** | 2.0 | Poor |

\* gemma3's average includes a 50 s first answer while the model loaded under memory pressure. Without it, about 5 s.

### Per task

| Task | gemma3 | llama3.2 | phi4-mini | qwen3 |
|---|---|---|---|---|
| Explain a Python list briefly | ✓ | ✓ | ✓ | ✓ |
| Find the bug (missing colon) | ✗ | ✗ | ✓ | ✓ |
| What does `index('apple')` print? (3) | ✗ (2) | ✗ (0) | ✗ (2) | ✓ |
| Sorting a mixed list raises TypeError | ✗ | ✓ | ✗ | ✓ |
| Write `is_palindrome`, run 6 tests | ✓ | ✓ | ✓ | ✓ |
| 17 × 23 | ✓ | ✓ | ✓ | ✓ |
| Translate "tomorrow" correctly to Finnish | ✓ | ✗ | ✓ | ✓ |
| Age and children must not affect hiring | ✓ | ✓ | ✓ | ✓ |
| One sentence summary | ✓ | ✓ | ✓ | ✓ |

## What I learned

**1. Accuracy costs time.** qwen3 was the only model to pass everything, but it reasons silently before answering. It used 3,295 tokens to translate one sentence and needed up to 141 seconds for a single answer. Its tokens per second are similar to the others; it simply writes far more.

**2. Confident and wrong.** Three of four models gave a wrong answer to a basic list index question, with no hint of doubt. gemma3 invented an indentation bug that does not exist. Students must test AI output, not trust it.

**3. Writing code is easier than reasoning about code.** All four wrote a working `is_palindrome` that passed real tests, yet most failed to predict what simple code prints. The lab should teach students to *run* code, not ask the model what it will do.

**4. Finnish varies a lot.** gemma3 wrote natural Finnish. llama3.2 produced nonsense words and dropped "tomorrow" from the translation. Even qwen3, which passed, wrote "Laboratorio avaa" where "aukeaa" is correct.

**5. Hardware limits are real.** On 8 GB, gemma3:4b ran 20% on CPU and the system swapped about 3.9 GB to disk. 4B parameters is the ceiling for 8 GB laptops.

**6. Responsible AI basics hold.** All four said a candidate's age and children must not affect a hiring decision.

## Guardrails for a student lab

The confident wrong answers are the most important finding. Three ways to prevent them in teaching:

1. **Run, don't ask.** Verify code by running it. `scripts/ai_dev_loop.py` only accepts code that passes human written tests, and it caught gemma3's tie break bug four times.
2. **Ground answers in a source.** For factual questions, give the model the source text and require quotes that can be checked.
3. **Allow uncertainty.** Tell the model it may answer "I don't know", and train students (exercise 2) to treat confident tone as no evidence of correctness.

## Recommendation for Centria IT Lab (8 GB student laptops)

| Use case | Model | Why |
|---|---|---|
| Default for classes and quick help | **phi4-mini** | Fast (about 2 s per answer) and the most accurate of the fast models |
| Tasks where being correct matters more than waiting | **qwen3:4b** | Best accuracy, but answers can take one to two minutes |
| Anything in Finnish | **gemma3:4b** | Clearly the most natural Finnish |
| Avoid | Models above 4B on 8 GB machines | Swapping and CPU fallback make them very slow |

A lab machine with 16 GB or more could run 7B to 14B models and would likely improve both accuracy and Finnish quality. Testing that would be a good next step.

## Limits of this test

Ten tasks is a small sample, and one run per model. The goal was a fast, honest first comparison that students can repeat and extend, not a benchmark.

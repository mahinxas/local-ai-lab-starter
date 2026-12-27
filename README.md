# Local AI Lab Starter

A starter kit for learning locally run AI and AI assisted software development, built for student laptops.

Built and tested by **MD Mazharul Islam**, final year IT student at Centria University of Applied Sciences.

**The goal:** a student with an ordinary laptop can install a local language model, understand what it can and cannot do, and use it to build real software, all without sending data to the cloud.

## Key findings (MacBook M3, 8 GB RAM)

| | |
|---|---|
| **Speed** | 3B to 4B models run at 27 to 44 tokens per second. Fast enough for live classroom use. |
| **Hardware ceiling** | 4B is the limit on 8 GB. gemma3:4b ran 20% on CPU and the system swapped about 3.9 GB to disk. |
| **Accuracy vs. time** | qwen3:4b passed 9/9 tests but averaged 55 s per answer. phi4-mini passed 7/9 in about 2 s. |
| **Confidently wrong** | 3 of 4 models got a basic list index question wrong without any hint of doubt. |
| **Finnish** | gemma3:4b wrote natural Finnish. llama3.2:3b produced nonsense words and dropped meaning. |
| **AI coding loop** | With a clear spec and tests, 3 of 4 models wrote correct code first try. gemma3 repeated the same bug for 4 rounds. |

### Recommendation for 8 GB student laptops

| Use | Model |
|---|---|
| Default for classes | **phi4-mini** (fast, most accurate of the fast models) |
| When correctness matters more than speed | **qwen3:4b** |
| Finnish language tasks | **gemma3:4b** |

Full analysis: [docs/02-model-comparison.md](docs/02-model-comparison.md)

## What is in this repo

| Part | Where |
|---|---|
| Setup guide with real problems and fixes | [docs/01-setup-guide.md](docs/01-setup-guide.md) |
| Model comparison: 4 models, 10 tasks, auto graded | [docs/02-model-comparison.md](docs/02-model-comparison.md), [results/eval_results.md](results/eval_results.md) |
| AI assisted development workflow (define, plan, code, test, iterate) | [docs/03-ai-dev-workflow.md](docs/03-ai-dev-workflow.md) |
| Four student exercises | [exercises/](exercises/README.md) |
| Setup notes as they happened | [notes/day1-log.md](notes/day1-log.md) |

## Scripts

| Script | What it does |
|---|---|
| `scripts/check_setup.py` | Checks Ollama, lists models, quick speed test |
| `scripts/evaluate.py` | Runs 10 test prompts on every model, grades them, writes a report |
| `scripts/ai_dev_loop.py` | Runs a full AI coding loop against real tests and logs every step |

All scripts use only the Python standard library.

## Quick start

```bash
brew install ollama
brew services start ollama
ollama pull phi4-mini
git clone https://github.com/mahinxas/local-ai-lab-starter.git
cd local-ai-lab-starter
python3 scripts/check_setup.py
python3 scripts/evaluate.py phi4-mini
```

## Tested on

MacBook with Apple M3, 8 GB RAM, macOS 27, Ollama 0.40.25, Python 3.14. Models: llama3.2:3b, gemma3:4b, qwen3:4b, phi4-mini.

## Next steps

* Repeat the comparison on a 16 GB machine with 7B to 14B models
* Connect FairPrompt (my thesis project) to a local model and compare it with Gemini
* Add Windows setup notes

# Local AI Lab Starter

A starter kit for learning locally run AI and AI assisted software development, built for student laptops.

Built and tested by **MD Mazharul Islam**, final year IT student at Centria University of Applied Sciences.

**The goal:** a student with an ordinary laptop can install a local language model, understand what it can and cannot do, and use it to build real software, all without sending data to the cloud.

## Key findings (MacBook M3, 8 GB RAM)

| | |
|---|---|
| **Speed** | 3B to 4B models run at 27 to 44 tokens per second. Fast enough for live classroom use. |
| **Hardware ceiling** | 4B is the limit on 8 GB. gemma3:4b ran 20% on CPU and the system swapped about 3.9 GB to disk. |
| **Accuracy vs. time** | qwen3:4b passed all 9 auto graded tests but averaged 55 s per answer. phi4-mini passed 7 of 9 in about 2 s. |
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

### How a student lab can guard against confident wrong answers

* **Run, don't ask** (built in). Students check code by running it, not by asking the model what it does. `scripts/ai_dev_loop.py` only accepts code that passes a fixed set of tests. The scripts and tests were written with AI help.
* **Ground answers in a source** (recommended). For facts, give the model the text it should answer from and require it to quote it, then check the quote exists.
* **Allow uncertainty** (recommended). Lab prompts should tell the model it may say "I don't know". Exercise 2 already trains students to spot answers that sound sure but are wrong.

## Privacy and reproducibility

Check that a lab run stays on the machine:

```bash
lsof -nP -i -a -c ollama
```

While a model is answering, this should only show `127.0.0.1:11434`, the local server. On the test machine that was the only connection. For a stronger test, turn off Wi-Fi and run `python3 scripts/evaluate.py phi4-mini`: it still works, because inference is fully local. Internet is only needed to download models.

All tests run at temperature 0 with a fixed seed, and each prompt is a fresh request, so a rerun on the same machine and model versions should give the same answers.

## What is in this repo

| Part | Where |
|---|---|
| Setup guide with real problems and fixes | [docs/01-setup-guide.md](docs/01-setup-guide.md) |
| Model comparison: 4 models, 10 tasks (9 auto graded, 1 judged by hand) | [docs/02-model-comparison.md](docs/02-model-comparison.md), [results/eval_results.md](results/eval_results.md) |
| AI assisted development workflow (define, plan, code, test, iterate) | [docs/03-ai-dev-workflow.md](docs/03-ai-dev-workflow.md) |
| Five student exercises | [exercises/](exercises/README.md) |
| Setup notes as they happened | [notes/setup-log.md](notes/setup-log.md) |

## Scripts

| Script | What it does |
|---|---|
| `scripts/check_setup.py` | Checks Ollama, lists models, quick speed test |
| `scripts/evaluate.py` | Runs 10 test prompts on every model, auto grades 9 of them (the Finnish free answer is judged by hand), writes a report |
| `scripts/ai_dev_loop.py` | Runs a full AI coding loop against real tests and logs every step |
| `scripts/json_output.py` | Compares plain prompt, JSON mode and JSON schema for structured output |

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

## From one laptop to a shared lab

This repo runs Ollama on one laptop for one user. That is the right start: setup takes minutes and nothing leaves the machine. A shared Centria IT Lab is a different problem:

| Situation | Suggested setup |
|---|---|
| Each student on their own laptop | Ollama locally (this repo) |
| A small group sharing one lab machine | Ollama on that machine with Open WebUI as a browser interface, so students need no install |
| Many students or a company project at the same time, on an NVIDIA GPU server | vLLM, which handles many parallel requests far better than Ollama |

Ollama and vLLM both offer an OpenAI compatible API, so code written against this repo can move to a lab server by changing one URL. The right choice depends on hardware and the number of users at once, which I would measure before deciding.

## License

MIT. Free to use and adapt in coursework. See [LICENSE](LICENSE).

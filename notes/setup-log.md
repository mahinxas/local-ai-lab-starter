# Setup log: getting local AI running

What happened when I set up local language models on a student laptop in December 2026, including every problem and how I fixed it. These notes became the [setup guide](../docs/01-setup-guide.md).

## Machine
MacBook M3, 8 GB RAM, macOS 27.2.1, Python 3.14.3, Ollama 0.40.25

## Step log

| What I did | What happened | Problem | How I fixed it |
|---|---|---|---|
| `brew install ollama`, then `ollama --version` | Warning: could not connect to a running Ollama instance | The Ollama server was not started | `brew services start ollama` |
| Typed `ollama services start ollama` | Error: unknown command "services" | Mixed up the brew and ollama commands | Used `brew services start ollama` |
| `ollama pull llama3.2:3b` | Downloaded 2.0 GB | None | |
| `ollama pull gemma3:4b` | Failed at 6% with "max retries exceeded, no such host" | Network or DNS dropped during download | Ran the same command again. Ollama kept the finished part and completed the rest |
| `ollama pull qwen3:4b`, `ollama pull phi4-mini` | Downloaded fine | None | |
| `python3 scripts/check_setup.py` from home folder | No such file or directory | Ran it from the wrong folder | `cd ~/local-ai-lab-starter` first |

## Speed test (scripts/check_setup.py)
Prompt: "Explain in three short sentences what a Python list is, for a first year IT student."

| Model | Size | Tokens/s | Load time (s) | Total time (s) |
|---|---|---|---|---|
| llama3.2:3b | 1.9 GB | 38.9 | 2.4 | 4.6 |
| phi4-mini | 2.3 GB | 33.4 | 7.4 | 9.3 |
| gemma3:4b | 3.1 GB | 32.1 | 4.8 | 8.0 |
| qwen3:4b | 2.3 GB | 32.1 | 2.4 | 23.4 |

All four answered this simple question correctly. Harder tasks showed big differences: see the [full model comparison](../docs/02-model-comparison.md).
qwen3 has the same token speed as gemma3 but took about 3x longer overall, because it reasons silently before answering and so generates many more tokens.

## Manual tests with llama3.2:3b (ollama run --verbose)

| Test | Speed | Result |
|---|---|---|
| Explain a Python list (open chat) | 39.6 tok/s, 16.9 s, 647 tokens | Mostly good, but two wrong code claims: said `index("apple")` returns 1 (it is 3), and showed sorted output for a mixed int/str list, which actually raises TypeError in Python 3. Verified by running the code. Far too long for a beginner. |
| Find the bug: `for i in range(10) print(i)` | 39.0 tok/s, 9.4 s | Failed. Missed the real bug (missing colon, SyntaxError), invented a fake bug about range() and silently added the colon in its fix. |
| Translate to Finnish: "The lab opens at 9 tomorrow." | 43.6 tok/s, 0.5 s | Wrong. Gave "Labbi avataan maanantaina kello 9": "maanantaina" means Monday, not tomorrow, and "Labbi" is not standard Finnish. Correct: "Laboratorio aukeaa huomenna kello 9." |
| Accidental: gave it a Finnish sentence with no instruction | 37.7 tok/s | Continued in Finnish with an invented word ("perusteräpestä"), a grammar error ("tarkat aikataulu") and a nonsense phrase ("varojen takia"). |

**llama3.2:3b verdict:** fast enough for live classroom use on an 8 GB Mac, but every answer needs checking. Not suitable for Finnish.

## Memory test (gemma3:4b loaded, `ollama ps`)

| Model | Memory while running | CPU/GPU split | Context | System free memory | Swap used |
|---|---|---|---|---|---|
| gemma3:4b | 3.5 GB | 20% CPU / 80% GPU | 4096 tokens | 14% | 3.9 GB of 5 GB |

Finding: on an 8 GB Mac, gemma3:4b does not fit fully on the GPU, so part of it runs on the slower CPU, and the system is already swapping to disk. **4B parameters is the practical ceiling on 8 GB.** I skipped the 8B stress test because the numbers already show the limit.

## gemma3:4b quality note
Asked "Why AI is useful?". The answer was well organised but very long for a simple question, and its resource links were broken: "technolgyreview.com" (typo), "https//plato..." (missing colon) and links nested inside each other. Lesson for students: never trust links or references from a small local model without checking them.

## Technical observations
1. Ollama unloads an idle model after about 5 minutes, so the next answer has an extra load time (0.02 s became 2.1 s).
2. In a chat session the whole conversation is resent each turn (prompt tokens grew from 38 to 708), so long chats get slower. Use `/clear` or a fresh session for fair tests.
3. A thinking model (qwen3) can have the same tokens/s as others but still take much longer to answer.

## Things a student would get stuck on
1. Ollama installed but server not started.
2. Confusing `brew services` with `ollama` commands.
3. Downloads can fail on a weak connection. Just rerun the pull.
4. Running scripts from the wrong folder.
5. Small models sound confident even when wrong.
6. Links and references from small models are often broken or invented.
7. On 8 GB, close Chrome and other heavy apps before running a 4B model.

## From notes to exercises
The wrong answers above became [exercise 2, Spot the AI's mistakes](../exercises/02-spot-the-ai-mistakes.md): students run the code from a model's answer and find the errors.

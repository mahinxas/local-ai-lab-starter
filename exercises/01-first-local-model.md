# Exercise 1: Your first local model

**Time:** 30 to 45 minutes
**You need:** Ollama installed (see `docs/01-setup-guide.md`)
**You will learn:** how to run a model offline, how to read its speed, and why model size matters.

## Part A: Run it

1. Download a small model:
   ```bash
   ollama pull llama3.2:3b
   ```
2. Start it with speed information:
   ```bash
   ollama run llama3.2:3b --verbose
   ```
3. Ask: `Explain what an API is to a first year student.`
4. Find the line `eval rate` under the answer. Write down the number.

## Part B: Turn off your Wi-Fi

5. Turn off Wi-Fi and ask another question.
6. Does it still work? Write one sentence on what this means for private data.

## Part C: Compare two sizes

7. Pull a bigger model and ask the same question:
   ```bash
   ollama pull gemma3:4b
   ollama run gemma3:4b --verbose
   ```
8. While it is running, open a second terminal and run `ollama ps`.

Fill in this table:

| Model | Size on disk | eval rate (tokens/s) | Memory in `ollama ps` | CPU/GPU split |
|---|---|---|---|---|
| llama3.2:3b | | | | |
| gemma3:4b | | | | |

## Questions to answer

1. Which model was faster? Why do you think so?
2. Did `ollama ps` show 100% GPU for both? If not, what does that tell you about your laptop's memory?
3. Would you use this model for a task with private company data? Why or why not?

## Expected result

On an 8 GB laptop, a 3B model gives roughly 35 to 40 tokens per second. A 4B model is a little slower and may not fit fully on the GPU (for example, "20%/80% CPU/GPU").

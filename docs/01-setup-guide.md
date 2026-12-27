# Setup guide: run a language model on your own laptop

This guide takes about 30 minutes plus download time. At the end you will have language models running fully offline on your laptop.

It was written while setting up a MacBook M3 with 8 GB RAM. Every problem in the "Common problems" table really happened.

## Before you start

| You need | Why |
|---|---|
| 8 GB RAM or more | The model is loaded into memory |
| About 10 GB free disk | Each small model is 2 to 3.5 GB |
| Internet for the download | After that, everything works offline |

**Rule of thumb from my tests:** with 8 GB RAM, use models of about 4B parameters or smaller. A 4B model already pushes part of its work to the CPU and the system starts swapping to disk. Close Chrome and other heavy apps first.

## Step 1: Install Ollama

**macOS** (with Homebrew)
```bash
brew install ollama
```
**macOS or Windows** (without Homebrew): download the installer from ollama.com.

## Step 2: Start the Ollama server

Installing is not enough. The server must be running.

```bash
brew services start ollama
```
This keeps it running in the background, also after a restart. (Using the app from ollama.com does this for you.)

Check it:
```bash
ollama --version
```
You should see `ollama version is ...` with **no warning**.

## Step 3: Download models

```bash
ollama pull llama3.2:3b
ollama pull gemma3:4b
ollama pull qwen3:4b
ollama pull phi4-mini
```
If a model name is not found, check ollama.com/library for the current name.

## Step 4: Talk to a model

```bash
ollama run llama3.2:3b --verbose
```
Type a question. `--verbose` shows the speed (`eval rate`) after each answer.

Useful commands inside the chat:
* `/clear` starts a fresh conversation (the model forgets the earlier messages)
* `/bye` exits

## Step 5: Check memory use

While a model is running, open another terminal:
```bash
ollama ps
```
Look at the `PROCESSOR` column. `100% GPU` is ideal. Something like `20%/80% CPU/GPU` means the model did not fit in GPU memory and will be slower.

## Step 6: Check your whole setup

```bash
git clone https://github.com/mahinxas/local-ai-lab-starter.git
cd local-ai-lab-starter
python3 scripts/check_setup.py
```

## Common problems

| Problem | Cause | Fix |
|---|---|---|
| `Warning: could not connect to a running Ollama instance` | Server not started | `brew services start ollama` |
| `Error: unknown command "services" for "ollama"` | Typed `ollama services` instead of `brew services` | `brew services start ollama` |
| Download stops with `max retries exceeded ... no such host` | Network dropped during download | Run the same `ollama pull` again. It continues where it stopped |
| `can't open file ... scripts/check_setup.py` | Running from the wrong folder | `cd local-ai-lab-starter` first |
| First answer after a break is slow | Ollama unloads idle models after about 5 minutes | Normal. The next answers are fast again |
| Chat gets slower the longer it goes | The whole conversation is sent to the model every turn | Use `/clear` |
| Mac becomes slow, memory pressure yellow or red | Model too big for your RAM | Use a smaller model, close other apps |

## What next

Go to [`exercises/`](../exercises/README.md) and start with exercise 1.

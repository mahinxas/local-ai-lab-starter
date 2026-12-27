# Exercise 5: Make the model reply in JSON

**Time:** 20 to 30 minutes
**You need:** Ollama with `phi4-mini` (or any model), Python 3
**You will learn:** how to get reliable, machine readable output from a model, which every real AI app needs.

## Why this matters

If your program needs data from a model (a name, a number, a yes or no), free text is useless. Your code must be able to read the answer every time.

## Step 1: Run the demo

```bash
python3 scripts/json_output.py
```

It asks the model to extract course info from one sentence in three ways.

## Step 2: Record what happened

| Method | Did `json.loads` work? | Type of `credits` |
|---|---|---|
| 1. Plain prompt ("reply in JSON") | | |
| 2. JSON mode (`format="json"`) | | |
| 3. JSON schema (`format=<schema>`) | | |

What happened on our test machine (phi4-mini):
1. **Plain prompt:** the model wrapped the JSON in ```` ```json ```` fences, so `json.loads` **failed**.
2. **JSON mode:** valid JSON, but `credits` came back as the text `"5"`, not the number 5.
3. **JSON schema:** valid JSON and `credits` was a real integer. This is the reliable way.

## Step 3: Change it yourself

1. Add a new field `"semester"` to the schema in `scripts/json_output.py` and add "in autumn 2027" to the text. Does the model fill it in?
2. Run it with another model: `python3 scripts/json_output.py llama3.2:3b`. Same results?
3. Change the text to one that has **no** teacher. What does the model put in `teacher`? Is that a problem?

## Step 4: Think

1. Which method would you use in a real app, and why?
2. The schema guarantees the **format**, but does it guarantee the **content** is correct? How would you check that?

## Answer for the teacher

Use a schema. It guarantees the shape and types, not the truth: in question 3 the model may invent a teacher. Real apps still need validation and, for important data, a human check.

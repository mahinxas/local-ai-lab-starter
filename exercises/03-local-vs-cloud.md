# Exercise 3: Local model or cloud model?

**Time:** 45 minutes
**You need:** Ollama with one model, and access to any cloud AI (for example Gemini, ChatGPT or Claude)
**You will learn:** when a local model is the right choice and when it is not.

## Part A: Same tasks, two models

Give these four tasks to both a local model and a cloud model. Use a fresh chat for each task.

1. `Write a Python function that checks if an email address is valid. Include 3 test cases.`
2. `Translate to Finnish: "Please return your laptop to the IT desk by Friday."`
3. `Summarise this in one sentence:` (paste a paragraph from any course material)
4. `What is 248 * 37? Answer with only the number.`

| Task | Local model correct? | Cloud model correct? | Local time (s) | Notes |
|---|---|---|---|---|
| 1. Email function | | | | Run the code to check |
| 2. Finnish | | | | |
| 3. Summary | | | | |
| 4. Math | | | | Correct answer: 9176 |

## Part B: Think like a company

A local company wants AI to help with these jobs. For each one, choose **local** or **cloud** and give one reason.

| Job | Local or cloud? | Reason |
|---|---|---|
| Summarising customer complaints that include names and phone numbers | | |
| Writing marketing text for the company website | | |
| Helping developers understand their own private source code | | |
| Translating a contract into Finnish | | |
| A chatbot that must work in a factory with no internet | | |

## Discussion

1. What does a company gain by running AI locally? What does it lose?
2. What hardware would a company need to run a better local model than yours?

## Points to look for (teacher)

Local wins on privacy (data never leaves the machine, simpler GDPR), offline use and no per-request cost. Cloud wins on quality, Finnish language ability and no hardware needed. Personal data and private code lean towards local. Important text such as contracts needs the better model and a human check.

# Exercise 2: Spot the AI's mistakes

**Time:** 30 minutes
**You need:** Python 3 and a terminal
**You will learn:** that a model can sound confident and still be wrong, and how to check it.

Every answer below is a **real answer** from `llama3.2:3b` running locally. Each one has at least one error. Your job is to find it and prove it.

## Answer 1

Question: *Explain what a Python list is.* Part of the model's answer:

```python
my_list = [1, 2, 3, "apple", "banana"]
print(my_list.index("apple"))  # prints 1
```
> "This tells us that the word 'apple' is the second item in the list."

```python
my_list.append("orange")
my_list.sort()
print(my_list)  # prints [1, 2, 3, "apple", "banana", "orange"]
```

**Task:** Run both snippets in Python. What really happens? Write the correct output for each.

## Answer 2

Question: *Find the bug: `for i in range(10) print(i)`*

> "The bug in this code is that the range function in Python is exclusive of the end value. When `i` equals 10, it will not be printed. To fix this, change it to `range(11)`."

**Task:** Run the original line. What error do you get? What is the real bug? What did the model's "fixed" code change without telling you?

## Answer 3

Question: *Translate to Finnish: "The lab opens at 9 tomorrow."*

> "Labbi avataan maanantaina kello 9."

**Task:** What is wrong with this translation? (Hint: look up "maanantaina".) Write a correct translation.

## Answer 4

The model gave these "resources for further learning":

```
https://www.technolgyreview.com/topic/artificial-intelligence/
https//plato.stanford.edu/entries/artificial-intelligence/
```

**Task:** Find the mistakes in both links.

## Reflection

1. Which mistake would be hardest to notice if you did not test anything?
2. Write three rules for yourself for using AI answers in your own projects.

---

## Answers for the teacher

1. `index("apple")` prints `3` (fourth item). `sort()` on mixed numbers and strings raises `TypeError: '<' not supported between instances of 'str' and 'int'`.
2. `SyntaxError`: the colon is missing after `range(10)`. The model invented a fake bug and silently added the colon in its "fix".
3. "maanantaina" means "on Monday", not "tomorrow". "Labbi" is not standard Finnish. Correct: "Laboratorio aukeaa huomenna kello 9."
4. "technolgyreview" is misspelled. "https//" is missing the colon.

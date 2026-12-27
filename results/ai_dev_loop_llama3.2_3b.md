# AI assisted development loop with `llama3.2:3b`

Workflow: define task, plan, code, test, iterate. Tests are written by a human and run for real.

## 1. Task (written by a human)

```
Write a Python function pick_model(ram_gb, models).

Spec:
- models is a list of dicts like {"name": "llama3.2:3b", "size_gb": 2.0, "quality": 3}
- A model fits if its size_gb is at most half of ram_gb (the other half is left for the system and apps).
- Return the name of the fitting model with the highest quality.
- If two fitting models have the same quality, return the smaller one (lower size_gb).
- If no model fits, return None.
- If ram_gb is 0 or negative, raise ValueError.
- Use only the Python standard library.
```

## 2. Plan (from the model)
*4.9 s*

Here are the steps I will take:

* Define the function signature with the given parameters (ram_gb and models).
* Filter the models to only include those that fit within the available RAM.
* Sort the fitting models by quality in descending order and then by size_gb in ascending order.
* Return the name of the top model in the sorted list.
* Check if the input ram_gb is valid (non-negative) and raise a ValueError if it's not.
* Handle the case where no models fit by returning None.

## 3.1 Code, round 1
*2.6 s*

```python
def pick_model(ram_gb, models):
    if ram_gb <= 0:
        raise ValueError("RAM must be a positive number")

    fitting_models = [model for model in models if model["size_gb"] <= ram_gb / 2]
    if not fitting_models:
        return None

    fitting_models.sort(key=lambda model: (-model["quality"], model["size_gb"]))
    return fitting_models[0]["name"]
```

**Test result:** all tests passed

## 4. Outcome

**Passed after 1 round(s)** (maximum 4).

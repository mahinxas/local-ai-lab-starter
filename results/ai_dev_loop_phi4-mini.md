# AI assisted development loop with `phi4-mini`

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
*8.0 s*

- Define a function `pick_model` that takes `ram_gb` and `models` as parameters.
- Check if `ram_gb` is 0 or negative; if so, raise a `ValueError`.
- Initialize an empty list to store fitting models.
- Iterate through each model in the `models` list.
- Check if the model's size_gb is at most half of `ram_gb`. If so, add it to the list of fitting models.
- Sort the list of fitting models by quality (descending) and then by size_gb (ascending).
- Return the name of the best fitting model or `None` if no models fit.

## 3.1 Code, round 1
*3.5 s*

```python
def pick_model(ram_gb, models):
    if ram_gb <= 0:
        raise ValueError("RAM size must be positive.")
    
    fitting_models = [model for model in models if model["size_gb"] <= ram_gb / 2]
    
    if not fitting_models:
        return None
    
    fitting_models.sort(key=lambda x: (-x["quality"], x["size_gb"]))
    
    return fitting_models[0]["name"]
```

**Test result:** all tests passed

## 4. Outcome

**Passed after 1 round(s)** (maximum 4).

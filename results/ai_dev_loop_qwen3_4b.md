# AI assisted development loop with `qwen3:4b`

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
*88.7 s*

- Check if ram_gb <= 0; if so, raise ValueError.
- Filter models where size_gb <= ram_gb / 2.0.
- If no models fit, return None.
- Sort fitting models by quality descending, then size_gb ascending.
- Return the name of the first model in the sorted list.

## 3.1 Code, round 1
*58.7 s*

```python
def pick_model(ram_gb, models):
    if ram_gb <= 0:
        raise ValueError("RAM size must be positive")
    
    fitting_models = [model for model in models if model['size_gb'] <= ram_gb / 2.0]
    
    if not fitting_models:
        return None
    
    sorted_models = sorted(fitting_models, key=lambda x: (-x['quality'], x['size_gb']))
    
    return sorted_models[0]['name']
```

**Test result:** all tests passed

## 4. Outcome

**Passed after 1 round(s)** (maximum 4).

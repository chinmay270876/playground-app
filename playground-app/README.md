# playground-app

A small shop domain (cart, pricing, inventory, orders) used as a controlled
test target for a self-healing codebase agent. `main` must always be green.

```
pip install -r requirements.txt
ruff check .
mypy src
pytest -q
```

---
applyTo: "**/*.py"
---
- Python 3.12, type hints everywhere (mypy --strict), ruff formatting.
- Pydantic models at I/O boundaries; pure functions for business rules.
- `with Session(...)` scopes; read ORM attributes before the session closes.
- pytest with fixtures; assert behaviour and side effects, not implementation details.

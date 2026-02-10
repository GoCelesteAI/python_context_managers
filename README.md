# Python Context Managers

Source code for **Python Tutorial for Beginners #25 - Context Managers**.

## Files

- `context_basics.py` — The `with` statement, class-based context managers (`__enter__`/`__exit__`), error handling
- `contextlib_decorators.py` — `@contextmanager` decorator, generator-based CMs, `suppress`
- `resource_manager.py` — Mini project: database, logger, and transaction context managers

## Running

```bash
python3 context_basics.py
python3 contextlib_decorators.py
python3 resource_manager.py
```

## Topics Covered

- File handling with `with open()`
- Class-based context managers (`__enter__` and `__exit__`)
- Timer context manager
- Error suppression in `__exit__`
- `@contextmanager` decorator from `contextlib`
- `contextlib.suppress` for silencing exceptions
- Nested context managers
- Transaction rollback pattern

# Code: Python and CircuitPython

## Python
- **Lint and format with ruff** (`ruff check`, `ruff format`) unless the project already uses something else.
- Type hints on public functions. Standard library first.
- Virtual environments per project. Pin dependencies.
- `pytest` for tests.
- Small scripts: `argparse`, exit codes that mean something, errors to stderr.

## CircuitPython
- **Follow the repo's pre-commit config.** CircuitPython library repos usually define lint and format hooks in pre-commit; run them before committing.
- **Memory is the constraint.** Import only what you use, avoid large literals, reuse buffers, `gc.collect()` around big allocations.
- Use maintained `adafruit_*` libraries over hand-rolled drivers.
- Keep `code.py` readable top to bottom: setup, then the main loop.
- **Secrets and Wi-Fi credentials in `settings.toml`,** read with `os.getenv`. Never committed.
- Fail soft: a network error should not crash the display loop.

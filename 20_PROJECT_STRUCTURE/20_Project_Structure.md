# 🐍 Python Engineering — 20. Professional Python Project Structure

> **Purpose:** Learn to organize a Python project so that it can grow, be tested, be installed, and be understood by a new team member in minutes.
>
> This chapter moves from a single script to modular applications, packages, the `src/` layout, configuration, logging, tests, dependency management, documentation, and a production-ready organization.
>
> **Important:** Structure is a tool, not a decoration. Use the smallest structure that fits the project, and let it grow when there is a reason.

---

# 🗺️ Chapter Roadmap

```text
20. Professional Python Project Structure
│
├── 01. Growing a Project
│   ├── Small Script Organization
│   ├── Modular Application Structure
│   ├── Package-Based Architecture
│   └── src/ Project Layout
│
├── 02. Architecture
│   ├── Layers
│   ├── Dependency Direction
│   └── Organize by Feature or by Layer
│
├── 03. Supporting Structure
│   ├── Configuration Structure
│   ├── Logging Structure
│   ├── Testing Structure
│   └── Entry Points
│
├── 04. Dependencies
│   ├── Dependency Management
│   ├── requirements.txt
│   ├── pyproject.toml
│   └── Lock Files
│
├── 05. Repository Files
│   ├── .gitignore
│   ├── README Documentation
│   ├── Docker
│   └── Continuous Integration
│
└── 06. Production
    ├── Production-Ready Organization
    ├── Practical Example
    └── Project Templates
```

---

# 🧠 01. Why Does Structure Matter?

**Project structure is the arrangement of files and the rules about which part may use which other part.**
Good structure answers questions before they are asked: Where do I add this feature? Where is the configuration? How do I run the tests?

```text
Bad structure                     Good structure
─────────────                     ──────────────
Nobody knows where code belongs   The place is obvious
A change breaks distant parts     Changes stay local
Tests need the real database      Parts can be tested alone
"It works only on my laptop"      One command sets up everything
```

### Choose by size

| Project | Structure |
|---|---|
| One task, under about 200 lines | One script |
| Several related tasks | Several modules |
| Application or library | Package with `src/` layout and tests |
| Several teams or services | Several packages or repositories |

---

# 📄 02. Small Script Organization

**Even a single-file script deserves a clear order: constants, functions, `main()`, and the entry-point guard.**

```python
# word_count.py
"""Count the most frequent words in a text file."""

import argparse
import sys
from collections import Counter
from pathlib import Path

DEFAULT_LIMIT = 3


# Pure logic: no files, no printing. Easy to test.
def count_words(text: str, limit: int = DEFAULT_LIMIT) -> list[tuple[str, int]]:
    return Counter(text.lower().split()).most_common(limit)


# The command-line interface lives in its own function.
def parse_args(argv: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--limit", type=int, default=DEFAULT_LIMIT)
    return parser.parse_args(argv)


# main() connects both and returns an exit code: 0 means success.
def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)

    try:
        text = args.path.read_text(encoding="utf-8")
    except FileNotFoundError:
        print(f"file not found: {args.path}", file=sys.stderr)
        return 1

    for word, count in count_words(text, args.limit):
        print(f"{word}: {count}")
    return 0


if __name__ == "__main__":
    # For this demonstration the arguments are given directly.
    # A real script calls: raise SystemExit(main())
    Path("sample.txt").write_text("to be or not to be", encoding="utf-8")
    print("exit code:", main(["sample.txt", "--limit", "2"]))
```

Output:

```text
to: 2
be: 2
exit code: 0
```

### Why `main(argv=None)`?

Tests can call `main(["file.txt"])` directly, while the command line uses the real arguments automatically.

---

# 🧩 03. Modular Application Structure

**When a script grows, split it by responsibility into modules, not by the number of lines.**

```text
expense_tracker/
├── main.py            ← entry point: connects everything
├── models.py          ← data classes
├── storage.py         ← reading and writing
├── reports.py         ← calculations
└── test_reports.py
```

### Signs that a split is needed

```text
You scroll a lot to find things
Comments such as "# ---- database functions ----"
Two people often edit the same file
You want to reuse a part in another project
```

### Signs of a bad split

```text
Circular imports
A module with only one tiny function
utils.py keeps growing
Every change touches five files
```

---

# 📦 04. Package-Based Architecture

**A package groups related modules in a directory and gives them a common name.**
The package name becomes the top-level import, so nothing collides with other libraries.

```text
shop/
├── __init__.py
├── models.py
├── pricing.py
└── storage/
    ├── __init__.py
    ├── base.py
    └── sqlite.py
```

```text
from shop.pricing import calculate_total
from shop.storage.sqlite import SqliteStorage
```

### What belongs in `__init__.py`?

Keep it small: the public names of the package, and perhaps the version.

```python
# mathkit/__init__.py
"""Small math helpers."""

__all__ = ["mean"]
__version__ = "0.1.0"


def mean(values):
    return sum(values) / len(values)
```

```python
from mathkit import __version__, mean

print(mean([1, 2, 3]), __version__)
```

Output:

```text
2.0 0.1.0
```

Do not connect to databases or read configuration in `__init__.py`: this code runs at every import.

---

# 🗂️ 05. `src/` Project Layout

**In the `src/` layout, the importable package lives inside a `src` directory instead of the project root.**

```text
shop-project/
├── pyproject.toml
├── README.md
├── src/
│   └── shop/
│       ├── __init__.py
│       └── pricing.py
└── tests/
    └── test_pricing.py
```

### Why the extra directory?

```text
Flat layout
  Python adds the current directory to sys.path, so "import shop" works
  in the project root even when the package is not installed correctly.
  Missing files are noticed only by the users.

src layout
  "import shop" works only after installation.
  Tests run against the installed package, exactly as users get it.
```

Install the project in editable mode once; afterwards code changes take effect immediately:

```bash
python -m pip install -e .
```

| | Flat layout | `src/` layout |
|---|---|---|
| Simple script or small app | ✅ Good | More than needed |
| Library that is published | Risky | ✅ Recommended |
| Application with tests | Works | ✅ Good |

---

# 🏛️ 06. Layers & Dependency Direction

**Layers separate business rules from technical details, and dependencies should point toward the business rules.**

```text
┌─────────────────────────────────────────────┐
│ Interface      CLI · web routes · jobs      │
├─────────────────────────────────────────────┤
│ Application    use cases: "place an order"  │
├─────────────────────────────────────────────┤
│ Domain         business rules and data      │  ← knows nothing about
├─────────────────────────────────────────────┤    the other layers
│ Infrastructure database · APIs · files      │
└─────────────────────────────────────────────┘
```

| Layer | May import | Must not import |
|---|---|---|
| Domain | Standard library | Web framework, database |
| Application | Domain | Concrete database classes |
| Infrastructure | Domain | Web routes |
| Interface | Application; it also connects everything | — |

### The test question

*Can I calculate a price without starting a database or a web server?* If yes, the direction is correct.

---

# 🧭 07. Organize by Feature or by Layer?

```text
By layer                      By feature
────────                      ──────────
shop/                         shop/
├── models/                   ├── orders/
│   ├── order.py              │   ├── models.py
│   └── user.py               │   ├── service.py
├── services/                 │   ├── storage.py
│   ├── order.py              │   └── routes.py
│   └── user.py               ├── users/
└── storage/                  │   ├── models.py
    ├── order.py              │   └── ...
    └── user.py               └── shared/
```

| | By layer | By feature |
|---|---|---|
| Small project | ✅ Simple | Often too much |
| Large project | One feature is spread everywhere | ✅ One feature, one place |
| Deleting a feature | Search in many directories | Delete one directory |

Start by layer, and change to features when the directories become large.

---

# ⚙️ 08. Configuration Structure

**All settings are read in one module, validated at start-up, and passed to the parts that need them.**

```python
# settings.py
import os
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class Settings:
    environment: str
    database_path: Path
    log_level: str

    @classmethod
    def load(cls, env: Mapping[str, str] = os.environ) -> "Settings":
        environment = env.get("APP_ENV", "development")
        if environment not in {"development", "test", "production"}:
            raise ValueError(f"unknown APP_ENV: {environment}")

        # A dangerous default must not be used silently in production.
        if environment == "production" and "DATABASE_PATH" not in env:
            raise ValueError("DATABASE_PATH is required in production")

        return cls(
            environment=environment,
            database_path=Path(env.get("DATABASE_PATH", "local.db")),
            log_level=env.get("LOG_LEVEL", "INFO").upper(),
        )


print(Settings.load({"LOG_LEVEL": "debug"}).log_level)

try:
    Settings.load({"APP_ENV": "production"})
except ValueError as error:
    print(error)
```

Output:

```text
DEBUG
DATABASE_PATH is required in production
```

### Rules

```text
One place reads os.environ
Other modules receive a Settings object or single values
No settings object is created at import time
.env for local values (ignored), .env.example for documentation (committed)
```

### Files inside a package

Never build a path from the current directory: it changes with the place from which the program is started. Use `importlib.resources` for data files that belong to a package.

```text
❌ open("templates/mail.txt")
✅ importlib.resources.files("shop").joinpath("templates/mail.txt").read_text()
```

---

# 🪵 09. Logging Structure

**Modules only create loggers; one function configures logging, and the entry point calls it once.**

```python
# logging_setup.py
import logging
import logging.config


def configure_logging(level: str = "INFO") -> None:
    logging.config.dictConfig({
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "plain": {"format": "%(levelname)s [%(name)s] %(message)s"},
        },
        "handlers": {
            "console": {
                "class": "logging.StreamHandler",
                "stream": "ext://sys.stdout",
                "formatter": "plain",
            },
        },
        "root": {"level": level, "handlers": ["console"]},
        # Quieter logs from a talkative library.
        "loggers": {"urllib3": {"level": "WARNING"}},
    })


configure_logging()
logging.getLogger("shop.orders").info("service started")
logging.getLogger("urllib3").info("hidden")
```

Output:

```text
INFO [shop.orders] service started
```

Server applications write logs to standard output; the platform (Docker, Kubernetes, systemd) collects them.

---

# 🧪 10. Testing Structure

**The `tests/` directory mirrors the package, so the test for a module is easy to find.**

```text
src/shop/pricing.py            → tests/unit/test_pricing.py
src/shop/storage/sqlite.py     → tests/integration/test_sqlite.py

tests/
├── conftest.py          ← shared fixtures
├── unit/                ← fast, no external systems
├── integration/         ← database, files, HTTP
└── data/                ← small example files
```

```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
addopts = "-ra --strict-markers"
markers = ["slow: tests that take more than one second"]
```

```bash
python -m pytest tests/unit       # during development
python -m pytest                  # everything, also in CI
```

---

# 🚪 11. Entry Points

**An entry point is the place where a program starts; it should be small and contain no business logic.**

| Way | Command | Defined by |
|---|---|---|
| Script | `python main.py` | `if __name__ == "__main__"` |
| Module | `python -m shop` | `src/shop/__main__.py` |
| Installed command | `shop` | `[project.scripts]` in `pyproject.toml` |

```text
src/shop/__main__.py

from shop.cli import main

raise SystemExit(main())
```

```toml
[project.scripts]
shop = "shop.cli:main"
```

After `python -m pip install -e .` the command `shop` is available in the environment.

---

# 📚 12. Dependency Management

**Dependency management makes sure that every computer uses compatible, known versions of the same packages.**

### Two kinds of lists

| | Declared requirements | Locked versions |
|---|---|---|
| Meaning | "I need requests 2.31 or newer, below 3" | "Use exactly requests 2.32.3" |
| Written by | You | A tool |
| File | `pyproject.toml` | `requirements.txt`, `uv.lock`, `poetry.lock` |
| Purpose | Compatibility | Repeatable installation |

### Version rules

```text
requests==2.32.3      exactly this version
requests>=2.31        this or newer
requests>=2.31,<3     no new major version
requests~=2.31        >=2.31 and <3
requests~=2.31.0      >=2.31.0 and <2.32
```

**Semantic versioning** (`MAJOR.MINOR.PATCH`): major = incompatible changes, minor = new features, patch = bug fixes. It is a promise, not a guarantee.

### Best practices

```text
One virtual environment per project
Applications: lock exact versions
Libraries: allow ranges, otherwise users get conflicts
Separate runtime and development dependencies
Update regularly in small steps, with tests
Remove packages that are no longer used
```

---

# 📃 13. `requirements.txt`

**`requirements.txt` is a plain list of packages for `pip install -r`.**

```text
# requirements.txt
requests>=2.31,<3
pydantic==2.10.4
```

```bash
python -m venv .venv
python -m pip install -r requirements.txt
```

### Generated lock file with pip-tools

```bash
python -m pip install pip-tools
pip-compile --extra dev -o requirements-dev.txt pyproject.toml
pip-sync requirements-dev.txt
```

`pip freeze > requirements.txt` also works, but it mixes your direct dependencies with everything they need, so nobody can see later what was really chosen.

---

# 🧾 14. `pyproject.toml`

**`pyproject.toml` is the standard configuration file of a modern Python project: metadata, dependencies, build system, and tool settings.**

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "shop"
version = "0.1.0"
description = "Order processing example"
readme = "README.md"
requires-python = ">=3.12"
dependencies = [
    "requests>=2.31,<3",
]

[project.optional-dependencies]
dev = ["pytest>=8", "ruff>=0.8", "mypy>=1.13"]

[project.scripts]
shop = "shop.cli:main"

[tool.hatch.build.targets.wheel]
packages = ["src/shop"]

[tool.ruff]
line-length = 88

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP"]

[tool.pytest.ini_options]
testpaths = ["tests"]
```

```bash
python -m pip install -e ".[dev]"     # project + development tools
```

### Reading it from Python

```python
import tomllib

text = """
[project]
name = "shop"
dependencies = ["requests>=2.31,<3"]
"""

project = tomllib.loads(text)["project"]
print(project["name"], project["dependencies"])
```

Output:

```text
shop ['requests>=2.31,<3']
```

### Tools that manage everything

**uv** and **Poetry** create the environment, resolve dependencies, and write a lock file. uv is very fast and works with the standard `[project]` table:

```bash
uv init shop
uv add requests
uv add --dev pytest
uv run pytest
```

Use **one** tool per project and describe it in the README.

---

# 🙈 15. `.gitignore`

**`.gitignore` lists files that must not enter version control: generated, local, large, or secret files.**

```text
# Python
__pycache__/
*.py[cod]
*.egg-info/
build/
dist/

# Virtual environments
.venv/
venv/

# Secrets and local settings
.env
*.pem

# Tools
.pytest_cache/
.mypy_cache/
.ruff_cache/
.coverage
htmlcov/

# Data and local databases
*.db
*.sqlite3
data/raw/

# Editors and operating systems
.idea/
.vscode/
.DS_Store
Thumbs.db
```

### ⚠️ It does not work backwards

A file that is already tracked stays tracked. Remove it from Git but keep it on disk:

```bash
git rm --cached .env
```

If the file contained a secret, the secret must also be **revoked**, because it remains in the history.

---

# 📘 16. README Documentation

**The README is the front door of a project: a new developer must be able to start by using it alone.**

```text
# Shop

Processes orders from the web shop and creates daily reports.

## Requirements
Python 3.12 or newer

## Setup
python -m venv .venv
.venv\Scripts\Activate.ps1        (Windows PowerShell)
source .venv/bin/activate         (Linux, macOS)
python -m pip install -e ".[dev]"

## Usage
shop report --day 2026-01-31

## Configuration
| Variable      | Default  | Meaning            |
| DATABASE_PATH | local.db | SQLite file        |
| LOG_LEVEL     | INFO     | Detail of the logs |

## Development
python -m pytest
ruff check .

## Project structure
src/shop/domain          business rules
src/shop/infrastructure  database and APIs
```

### Test your README

Follow it on a fresh computer or ask a colleague to do it. Every question they ask is a missing sentence.

---

# 🐳 17. Docker

**A container image packages the application with its Python version and dependencies, so that it runs the same everywhere.**

```dockerfile
FROM python:3.12-slim

WORKDIR /app

# Copy the dependency list first: this layer is reused
# as long as the dependencies do not change.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY pyproject.toml README.md ./
COPY src ./src
RUN pip install --no-cache-dir --no-deps .

# Do not run as root.
RUN useradd --create-home app
USER app

CMD ["shop"]
```

```text
Use a fixed Python version, not "latest"
Add .dockerignore (.git, .venv, .env, tests)
Never copy secrets into an image; pass them when the container starts
```

---

# 🤖 18. Continuous Integration

```yaml
# .github/workflows/ci.yml
name: ci
on: [push, pull_request]

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - run: python -m pip install -e ".[dev]"
      - run: ruff format --check .
      - run: ruff check .
      - run: mypy src
      - run: python -m pytest
```

The same commands should work on every laptop. CI does not replace local checks; it guarantees them.

---

# 🏭 19. Production-Ready Organization

```text
shop-project/
├── .github/workflows/ci.yml
├── .gitignore
├── .env.example
├── .pre-commit-config.yaml
├── CHANGELOG.md
├── Dockerfile
├── LICENSE
├── README.md
├── pyproject.toml
├── requirements.txt            ← locked versions
├── docs/
├── scripts/                    ← helper scripts for developers
├── src/
│   └── shop/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py              ← interface
│       ├── settings.py
│       ├── logging_setup.py
│       ├── domain/             ← business rules
│       │   ├── __init__.py
│       │   └── orders.py
│       ├── application/        ← use cases
│       │   ├── __init__.py
│       │   └── place_order.py
│       └── infrastructure/     ← database, APIs
│           ├── __init__.py
│           └── sqlite_orders.py
└── tests/
    ├── conftest.py
    ├── unit/
    └── integration/
```

### Other project types

```text
Web API          → add routes/ (interface) and migrations/
Data pipeline    → add pipelines/, sql/, and a data/ folder that Git ignores
Machine learning → add notebooks/, models/ (ignored), and configs/
Library          → no Dockerfile, no settings; focus on the public API and docs
```

---

# 🧪 20. Complete Practical Example

A minimal project with all layers. Each block is one file of the package `shop`.

```python
# shop/__init__.py
"""Order processing example."""
```

The domain contains only rules:

```python
# shop/domain.py
from dataclasses import dataclass


class InvalidOrder(ValueError):
    """The order breaks a business rule."""


@dataclass(frozen=True, slots=True)
class Order:
    customer: str
    quantity: int
    unit_price: int

    def __post_init__(self) -> None:
        if self.quantity <= 0:
            raise InvalidOrder("quantity must be positive")

    @property
    def total(self) -> int:
        total = self.quantity * self.unit_price
        # Business rule: 10 % discount from 10 pieces.
        return total * 90 // 100 if self.quantity >= 10 else total
```

The application layer describes the use case and the interface it needs:

```python
# shop/application.py
import logging
from typing import Protocol

from shop.domain import Order

logger = logging.getLogger(__name__)


class OrderRepository(Protocol):
    def add(self, order: Order) -> int: ...


class PlaceOrder:

    def __init__(self, orders: OrderRepository) -> None:
        self._orders = orders

    def __call__(self, customer: str, quantity: int, unit_price: int) -> int:
        order = Order(customer, quantity, unit_price)
        order_id = self._orders.add(order)
        logger.info("order %s placed, total %s", order_id, order.total)
        return order_id
```

The infrastructure implements the interface:

```python
# shop/infrastructure.py
import sqlite3

from shop.domain import Order


class SqliteOrderRepository:

    def __init__(self, connection: sqlite3.Connection) -> None:
        self._connection = connection
        connection.execute(
            "CREATE TABLE IF NOT EXISTS orders "
            "(id INTEGER PRIMARY KEY, customer TEXT, total INTEGER)"
        )

    def add(self, order: Order) -> int:
        with self._connection:
            cursor = self._connection.execute(
                "INSERT INTO orders (customer, total) VALUES (?, ?)",
                (order.customer, order.total),
            )
        return cursor.lastrowid
```

The entry point connects all parts:

```python
# shop/cli.py
import argparse
import logging
import sqlite3
import sys
from contextlib import closing

from shop.application import PlaceOrder
from shop.domain import InvalidOrder
from shop.infrastructure import SqliteOrderRepository


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="shop")
    parser.add_argument("customer")
    parser.add_argument("quantity", type=int)
    parser.add_argument("--price", type=int, default=100)
    parser.add_argument("--database", default=":memory:")
    args = parser.parse_args(argv)

    logging.basicConfig(level="INFO", stream=sys.stdout, format="%(levelname)s %(message)s")

    # The only place that knows all concrete classes.
    with closing(sqlite3.connect(args.database)) as connection:
        place_order = PlaceOrder(SqliteOrderRepository(connection))

        try:
            place_order(args.customer, args.quantity, args.price)
        except InvalidOrder as error:
            print(f"error: {error}")
            return 2

    return 0
```

Run it, here from Python instead of the terminal:

```python
from shop.cli import main

print(main(["Alice", "12"]))
print(main(["Bob", "0"]))
```

Output:

```text
INFO order 1 placed, total 1080
0
error: quantity must be positive
2
```

And a unit test that needs no database:

```python
# test_shop.py
import pytest

from shop.application import PlaceOrder
from shop.domain import InvalidOrder, Order


class InMemoryOrders:
    def __init__(self):
        self.items = []

    def add(self, order):
        self.items.append(order)
        return len(self.items)


@pytest.mark.parametrize(("quantity", "total"), [(1, 100), (9, 900), (10, 900)])
def test_discount_starts_at_ten(quantity, total):
    assert Order("Alice", quantity, 100).total == total


def test_order_is_stored():
    orders = InMemoryOrders()

    assert PlaceOrder(orders)("Alice", 2, 50) == 1
    assert orders.items == [Order("Alice", 2, 50)]


def test_invalid_order_is_not_stored():
    orders = InMemoryOrders()

    with pytest.raises(InvalidOrder):
        PlaceOrder(orders)("Alice", 0, 50)

    assert orders.items == []
```

### What this structure achieves

```text
The discount rule is tested in microseconds, without a database
SQLite can be replaced by PostgreSQL in one file
A web interface can reuse PlaceOrder without changes
Every file has one reason to change
```

---

# ⚠️ 21. Common Mistakes

```text
❌ Copying a huge enterprise structure for a small script
❌ Naming a module like a standard module: random.py, logging.py
❌ Changing sys.path instead of installing the project
❌ Circular imports between packages
❌ Work at import time
❌ Business logic inside web routes or the CLI
❌ Reading os.environ in twenty files
❌ Committing .venv, .env, data files, or __pycache__
❌ No minimum Python version
❌ Dependencies installed by hand but never written down
❌ A README that describes last year's project
❌ Paths that depend on the current directory
```

### Breaking a circular import

```text
orders.py imports users.py, and users.py imports orders.py

1. Move the shared part to a third module (best)
2. Let one side receive the object as an argument
3. Import inside the function (last resort)
```

---

# 🌍 22. Real-Life Project Applications

```text
Automation tool
→ One script or a small package with a CLI

Backend API
→ Layers, settings, migrations, Docker

Data pipeline
→ Package + scheduler, idempotent commands

Machine learning
→ src/ package for code, notebooks only for exploration

Open-source library
→ src/ layout, clear public API, changelog

Team project
→ README, CI, and the same commands for everyone
```

---

# 🎤 23. Interview Perspective

### Why use the `src/` layout?

Tests run against the installed package instead of accidentally importing files from the working directory, so packaging errors appear early.

### `requirements.txt` vs `pyproject.toml`?

`pyproject.toml` describes the project and the version ranges it supports. `requirements.txt` normally lists exact versions for a repeatable installation.

### Where should business logic live?

In a domain layer that does not depend on the web framework or the database.

### How do you avoid circular imports?

Let dependencies point in one direction, and move shared code to a lower-level module.

### What must never be committed?

Secrets, virtual environments, generated files, and large or private data.

### How would you structure a new service?

`src/` package with domain, application, infrastructure, and interface; a settings module; logging set up in the entry point; unit and integration tests; `pyproject.toml`, a lock file, CI, and a README.

---

# 🧪 24. Final Self-Test — 35 Questions

> **Rule:** Close the notes and answer from memory.

```text
1. What questions should a good structure answer?

2. When is one script enough?

3. In which order is a script organized?

4. Why should main() return an exit code?

5. Why does main(argv=None) help testing?

6. By what criterion do you split a module?

7. What are signs of a bad split?

8. What belongs in __init__.py?

9. What is the src/ layout, and why is it used?

10. What does an editable installation do?

11. Name the four layers and their tasks.

12. In which direction should dependencies point?

13. What may the domain layer import?

14. Compare organizing by layer and by feature.

15. Where should environment variables be read?

16. Why should settings not be created at import time?

17. Why are relative file paths dangerous?

18. Who configures logging?

19. How is the tests directory organized?

20. What is conftest.py for?

21. Name three kinds of entry points.

22. What does [project.scripts] do?

23. What is the difference between a declared and a locked dependency?

24. What does requests~=2.31 mean?

25. Explain semantic versioning.

26. Why should libraries not pin exact versions?

27. What is wrong with pip freeze as the only dependency list?

28. What are the main tables in pyproject.toml?

29. What belongs in .gitignore?

30. How do you stop tracking a file that is already committed?

31. Which sections does a good README have?

32. Why copy requirements.txt before the source in a Dockerfile?

33. Which checks should CI run?

34. How do you break a circular import?

35. What is the composition root, and where is it?
```

---

# 🏋️ 25. Practice Problems

```text
1. Take one of your old scripts and divide it into pure functions,
   parse_args(), and main().
2. Create the src/ layout for a package "notes" with a pyproject.toml,
   install it in editable mode, and add one test.
3. Write find_project_root(start) that walks upwards until it finds
   pyproject.toml.
4. Write a script that creates the standard folders of a new project.
5. Draw the import arrows between the modules of a project of yours.
   Do they point in one direction?
```

### Solutions for 3 and 4

```python
from pathlib import Path


# 3. Check the directory itself and then every parent.
def find_project_root(start: Path) -> Path:
    start = start.resolve()
    for folder in (start, *start.parents):
        if (folder / "pyproject.toml").is_file():
            return folder
    raise FileNotFoundError("no pyproject.toml found")


# 4. exist_ok makes the script safe to repeat; existing files stay.
def create_project(root: Path, package: str) -> list[str]:
    files = {
        "README.md": f"# {package}\n",
        "pyproject.toml": f'[project]\nname = "{package}"\nversion = "0.1.0"\n',
        ".gitignore": ".venv/\n__pycache__/\n.env\n",
        f"src/{package}/__init__.py": "",
        "tests/test_smoke.py": f"import {package}\n\n\ndef test_import():\n    assert {package}\n",
    }
    created = []

    for name, content in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists():
            path.write_text(content, encoding="utf-8")
            created.append(name)

    return created


root = Path("notes-project")
print(create_project(root, "notes"))
print(create_project(root, "notes"))
print(find_project_root(root / "src" / "notes").name)
```

Output:

```text
['README.md', 'pyproject.toml', '.gitignore', 'src/notes/__init__.py', 'tests/test_smoke.py']
[]
notes-project
```

---

# ⚡ 26. Quick Revision

```text
SCRIPT
→ Functions + main() + guard

MODULE
→ One responsibility

PACKAGE
→ Related modules under one name

SRC LAYOUT
→ Test what is installed

LAYERS
→ Interface, application, domain, infrastructure

DEPENDENCIES
→ Point toward the domain

SETTINGS
→ Read once, pass on

LOGGING
→ Configure in the entry point

PYPROJECT
→ Metadata, dependencies, tools

LOCK FILE
→ Exact versions

GITIGNORE
→ Generated, local, secret

README
→ Start without asking

CI
→ The same checks for everyone
```

---

# 🧠 27. Final Mental Model

```text
            Entry point (cli.py / main.py)
            │  load settings
            │  configure logging
            │  create and connect objects
            ↓
       Application  ──uses──→  Domain (pure rules)
            │                      ↑
            │ interface            │ uses
            ↓                      │
       Infrastructure ─────────────┘
      (database, APIs, files)

Around it: tests · pyproject.toml · lock file · README · CI
```

---

# ✅ 28. Chapter Completion Checklist

```text
GROWING
☐ Script structure
☐ Modules
☐ Packages
☐ src/ layout

ARCHITECTURE
☐ Layers
☐ Dependency direction
☐ Feature vs layer
☐ Composition root

SUPPORT
☐ Settings module
☐ Logging setup
☐ Test directory
☐ Entry points

DEPENDENCIES
☐ Virtual environment
☐ Version rules
☐ requirements.txt
☐ pyproject.toml
☐ Lock file

REPOSITORY
☐ .gitignore
☐ README
☐ Dockerfile
☐ CI workflow

REVISION
☐ I solved the practice problems.
☐ I can answer the 35 self-test questions.
```

---

# 🚀 Next Chapter

```text
18. Python for Data Engineering
        ↓
19. Python for AI & Machine Learning
        ↓
20. Professional Python Project Structure
        ↓
21. Python Interview Revision
```

> **Detailed learning:** `20_Project_Structure.md`
>
> **Next revision:** `20_Revision_Project_Structure.md`
>
> **Next chapter:** `21_Interview_Revision.md`

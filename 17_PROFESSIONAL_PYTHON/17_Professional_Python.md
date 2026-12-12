# 🐍 Python Engineering — 17. Professional Python Engineering

> **Purpose:** Learn the habits, tools, and design decisions that turn working code into code that a team can read, change, deploy, and trust.
>
> This chapter moves from PEP 8, naming, and clean code to documentation, typing, configuration, secrets, formatting, linting, refactoring, design patterns, monitoring, and production practices.
>
> **Important:** Code is read far more often than it is written. Every rule in this chapter serves one goal: making the next change cheap and safe.

---

# 🗺️ Chapter Roadmap

```text
17. Professional Python Engineering
│
├── 01. Style
│   ├── PEP 8
│   ├── Naming
│   ├── Imports & Organization
│   └── Code Formatting
│
├── 02. Clean Code
│   ├── Small Functions
│   ├── Guard Clauses
│   ├── Magic Values
│   ├── DRY, KISS & YAGNI
│   └── Comments
│
├── 03. Documentation & Types
│   ├── Docstrings
│   └── Type-Safe Python
│
├── 04. Configuration
│   ├── Configuration Management
│   ├── Environment Variables
│   └── Secret Management
│
├── 05. Observability
│   ├── Logging
│   └── Monitoring
│
├── 06. Quality Tools
│   ├── Linting
│   ├── Static Analysis
│   ├── pre-commit
│   └── Git Workflow
│
├── 07. Design
│   ├── Refactoring
│   ├── Reusable Components
│   ├── SOLID
│   ├── Design Patterns
│   └── Dependency Injection
│
└── 08. Production
    ├── Best Practices
    └── Practical Example
```

---

# 🧠 01. What Makes Code Professional?

**Professional code is correct, readable, tested, and safe to change by someone who did not write it.**
A script that works once on your laptop and a service that runs for years have different requirements.

| Script mindset | Engineering mindset |
|---|---|
| It works on my machine | It works in every environment |
| I know what this does | The code explains what it does |
| Errors are printed | Errors are handled, logged, and visible |
| Values are typed into the code | Configuration is separate |
| I will remember to check it | Tests and tools check it |

### Match the effort to the risk

A ten-line script for one afternoon does not need dependency injection. Applying every practice everywhere is also a mistake.

---

# 🎨 02. PEP 8 & Python Style

**PEP 8 is the official style guide for Python code; its main purpose is consistency.**
When all code looks the same, readers notice the *logic* instead of the layout.

```python
# Hard to read: crowded, unclear names.
def Calc(x,y,f = False):
  r=x*y
  if f==True: r=r*0.9
  return r


# PEP 8: clear spacing, names, and layout.
def calculate_total(price, quantity, has_discount=False):
    total = price * quantity

    if has_discount:
        total *= 0.9

    return total


print(Calc(10, 2, True) == calculate_total(10, 2, has_discount=True))
```

Output:

```text
True
```

### Most important rules

```text
4 spaces per indentation level, never tabs
Line length: the team agrees on a limit (79 in PEP 8; 88 or 100 are common)
2 blank lines around top-level functions and classes, 1 between methods
Spaces around operators and after commas
No space before "=" in keyword arguments: f(x=1)
Compare with None using "is" / "is not"
Write "if items:" instead of "if len(items) > 0:"
Write "if active:" instead of "if active == True:"
```

---

# 🏷️ 03. Naming

**A good name makes a comment unnecessary, because it says what a thing is or what a function does.**

| Kind | Style | Example |
|---|---|---|
| Variable, function | `snake_case` | `total_price`, `load_users()` |
| Class | `PascalCase` | `OrderService` |
| Constant | `UPPER_CASE` | `MAX_RETRIES` |
| Module, package | short `snake_case` | `user_store.py` |
| Internal | leading underscore | `_connection` |

### Guidelines

```text
Functions  → verbs:            send_email, calculate_tax
Variables  → nouns:            invoice, active_users
Booleans   → yes/no questions: is_valid, has_access, can_retry
Units      → part of the name: timeout_seconds, size_bytes
Collections → plural:          users, not user_list
```

| Weak | Better |
|---|---|
| `d`, `tmp`, `data2` | `days_until_expiry` |
| `process()` | `remove_duplicates()` |
| `flag` | `is_archived` |
| `get_user()` that creates one | `get_or_create_user()` |

A short name is fine in a small scope: `for x, y in points:`. The larger the scope, the more descriptive the name must be.

---

# 📂 04. Imports & Code Organization

**Imports go at the top of the file in three groups: standard library, third-party, and your own project.**

```text
import json                     # 1. standard library
from pathlib import Path

import requests                 # 2. third-party

from shop.orders import Order   # 3. own project
```

### Typical order inside a module

```text
     Module docstring
            ↓
         Imports
            ↓
        Constants
            ↓
  Classes and functions
            ↓
          main()
            ↓
if __name__ == "__main__"
```

### Rules

```text
No "from module import *"
No work at import time (no network, no files, no printing)
One clear responsibility per module
A module of 1,000 lines usually contains several modules
"utils.py" is a place where unrelated code hides; prefer a precise name
```

---

# 🧼 05. Small, Focused Functions

**A function should do one thing, at one level of detail, and its name should describe that thing completely.**
If you need the word "and" to describe a function, it probably does too much.

```python
# One function that parses, calculates, and formats.
def report(text):
    total = 0
    for line in text.splitlines():
        name, amount = line.split(",")
        total += int(amount)
    return f"Total: {total}"


# The same work in named steps. Each can be tested and reused.
def parse_amounts(text):
    return [int(line.split(",")[1]) for line in text.splitlines()]


def format_total(total):
    return f"Total: {total}"


def build_report(text):
    return format_total(sum(parse_amounts(text)))


print(report("a,1\nb,2") == build_report("a,1\nb,2"))
```

Output:

```text
True
```

### Signs that a function is too large

```text
It does not fit on one screen
Comments divide it into sections
It has more than about four or five parameters
A boolean parameter switches between two behaviours
You cannot describe it in one sentence
```

---

# 🚪 06. Guard Clauses

**A guard clause handles an invalid or special case immediately and returns, so that the main logic stays flat.**

```python
# Nested: the important line is hidden in the middle.
def ship_nested(order):
    if order:
        if order["paid"]:
            if order["items"]:
                return "shipped"
            else:
                return "empty"
        else:
            return "unpaid"
    else:
        return "missing"


# Flat: exceptions first, normal case last.
def ship(order):
    if not order:
        return "missing"
    if not order["paid"]:
        return "unpaid"
    if not order["items"]:
        return "empty"

    return "shipped"


cases = [None, {"paid": False}, {"paid": True, "items": []}, {"paid": True, "items": [1]}]
print([ship(case) for case in cases])
print([ship_nested(case) for case in cases] == [ship(case) for case in cases])
```

Output:

```text
['missing', 'unpaid', 'empty', 'shipped']
True
```

---

# 🔮 07. Magic Values

**A magic value is an unexplained number or string in the code; give it a name.**

```python
from enum import StrEnum

# Unclear: what is 86400? Why 3?
# if age > 86400 and role == 3: ...

SECONDS_PER_DAY = 24 * 60 * 60


class Role(StrEnum):
    ADMIN = "admin"
    USER = "user"


def may_delete(age_seconds, role):
    return age_seconds > SECONDS_PER_DAY and role == Role.ADMIN


print(may_delete(90_000, "admin"), SECONDS_PER_DAY)
```

Output:

```text
True 86400
```

---

# ⚖️ 08. DRY, KISS, YAGNI

| Principle | Meaning | Limit |
|---|---|---|
| **DRY** — Don't Repeat Yourself | One rule lives in one place | Two pieces of code that look alike but change for different reasons are not duplicates |
| **KISS** — Keep It Simple | Choose the simplest solution that works | Simple is not the same as short |
| **YAGNI** — You Aren't Gonna Need It | Do not build features for an imagined future | Does not apply to security and data safety |

### Rule of three

Copying code once is acceptable. At the third copy, extract a shared function, because by then you know what is really common. A wrong abstraction is more expensive than a little duplication.

---

# 💬 09. Comments

**Good comments explain *why*; the code itself should explain *what*.**

```text
❌ i += 1                 # add one to i
❌ # old version: total = price * 2      (Git remembers old code)

✅ # The API counts pages from 1, not from 0.
✅ # Retry only once: the provider locks the account after 3 failures.
✅ # TODO(#142): remove after all clients use v2.
```

A wrong comment is worse than no comment. When you change code, update the comment too.

---

# 📖 10. Documentation & Docstrings

**A docstring is the first string in a module, class, or function; it documents how to use the object.**
Tools, editors, and `help()` display it. Public functions deserve one; a tiny private helper usually does not.

```python
def transfer(source: dict, target: dict, amount: int) -> None:
    """Move money from one account to another.

    Args:
        source: Account that pays. Its balance is reduced.
        target: Account that receives the money.
        amount: Positive amount in the smallest currency unit.

    Raises:
        ValueError: If the amount is not positive or exceeds the balance.
    """
    if amount <= 0 or amount > source["balance"]:
        raise ValueError("invalid amount")

    source["balance"] -= amount
    target["balance"] += amount


print(transfer.__doc__.splitlines()[0])
```

Output:

```text
Move money from one account to another.
```

### Conventions

```text
First line: a short summary that ends with a period
Then: details, arguments, return value, exceptions
Choose one style for the whole project (Google, NumPy, or reST)
Do not repeat types that are already in the annotations
```

### Levels of documentation

| Document | Answers |
|---|---|
| `README.md` | What is it, and how do I start? |
| Docstrings | How do I use this function? |
| Comments | Why is it written this way? |
| Architecture notes (ADR) | Why did we choose this design? |
| `CHANGELOG.md` | What changed between versions? |

### Examples that test themselves

```python
import doctest


def slugify(title):
    """Return a URL-friendly version of a title.

    >>> slugify("Hello World")
    'hello-world'
    """
    return "-".join(title.lower().split())


print(doctest.testmod())
```

Output:

```text
TestResults(failed=0, attempted=1)
```

---

# 🏷️ 11. Type-Safe Python

**Type hints combined with a static checker in CI catch a whole class of errors before the code runs.**
Chapter 12 explained the syntax. In a professional project, the important part is *where* types are used and *that they are checked*.

```python
from dataclasses import dataclass
from typing import NewType

UserId = NewType("UserId", int)


@dataclass(frozen=True)
class User:
    id: UserId
    email: str


# The signature tells the full story: what goes in, what comes out,
# and that a user may not exist.
def find_user(users: dict[UserId, User], user_id: UserId) -> User | None:
    return users.get(user_id)


alice = User(UserId(1), "a@example.com")
print(find_user({alice.id: alice}, UserId(2)))
```

Output:

```text
None
```

### Best Practice

```text
Pass structured objects (dataclasses) instead of loose dictionaries
Make invalid states impossible: Enum instead of free text
Validate external data once at the boundary, then trust the types
Run mypy or Pyright in CI, otherwise hints slowly become wrong
```

---

# ⚙️ 12. Configuration Management

**Configuration is everything that differs between environments: addresses, limits, feature switches, and credentials.**
It must be separate from the code, so that the *same* code runs on a laptop, in tests, and in production.

```text
Code            → the same everywhere, stored in Git
Configuration   → different per environment
Secrets         → configuration that must stay confidential
```

### Typical order of precedence

```text
1. Command-line arguments      (strongest)
2. Environment variables
3. Configuration file
4. Defaults in the code        (weakest)
```

---

# 🌱 13. Environment Variables

**Environment variables are text values provided to a process from outside and are the most common way to configure services.**
They are always strings, so convert and validate them **once at start-up**. A clear failure at start is far better than a strange error three hours later.

```python
import os
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Settings:
    database_url: str = field(repr=False)     # may contain a password
    port: int = 8000
    debug: bool = False

    @classmethod
    def from_env(cls, env):
        missing = [name for name in ("DATABASE_URL",) if not env.get(name)]
        if missing:
            raise RuntimeError(f"missing settings: {', '.join(missing)}")

        return cls(
            database_url=env["DATABASE_URL"],
            port=int(env.get("PORT", "8000")),
            # bool("false") is True, so compare the text explicitly.
            debug=env.get("DEBUG", "false").lower() in {"1", "true", "yes"},
        )


# Real programs pass os.environ; tests can pass an ordinary dictionary.
print(Settings.from_env({"DATABASE_URL": "sqlite:///app.db", "DEBUG": "false"}))

try:
    Settings.from_env({})
except RuntimeError as error:
    print(error)
```

Output:

```text
Settings(port=8000, debug=False)
missing settings: DATABASE_URL
```

### `.env` files

A `.env` file holds variables for **local development** and is loaded by tools such as `python-dotenv` or `pydantic-settings`.

```text
.env          → real local values; listed in .gitignore; never committed
.env.example  → names and dummy values; committed as documentation
```

---

# 🔐 14. Secret Management

**A secret is any value that gives access: passwords, API keys, tokens, and private keys.**
Bots scan public repositories continuously, and a leaked key can be abused within minutes.

### Rules

```text
Never put secrets in source code, notebooks, or commit messages
Never log or print them
Never send them by chat or e-mail
Use a different secret for each environment
Give each secret the smallest possible permissions
Rotate secrets regularly, and immediately after a leak
```

### Where to keep them

| Situation | Place |
|---|---|
| Local development | `.env` (ignored by Git) or the OS keyring |
| CI | The CI system's encrypted secrets |
| Production | Secret manager (AWS Secrets Manager, Vault, …) |

### 🚨 A secret was committed — what now?

```text
Revoke the secret immediately
              ↓
       Create a new one
              ↓
     Check logs for abuse
              ↓
   Remove it from the code
              ↓
     Add a secret scanner
```

Deleting it in a new commit is **not** enough: it stays in the Git history.

### Passwords and random tokens

```python
import hashlib
import hmac
import secrets

# Tokens: use secrets, never random.
token = secrets.token_urlsafe(32)
print(len(token) >= 43)

# Passwords: store a slow, salted hash, never the password.
salt = secrets.token_bytes(16)
stored = hashlib.scrypt(b"correct horse", salt=salt, n=2**14, r=8, p=1)


def verify(password):
    candidate = hashlib.scrypt(password, salt=salt, n=2**14, r=8, p=1)
    # compare_digest takes the same time for every input.
    return hmac.compare_digest(candidate, stored)


print(verify(b"correct horse"), verify(b"wrong"))
```

Output:

```text
True
True False
```

In real applications prefer a maintained library such as `argon2-cffi`.

---

# 🪵 15. Professional Logging

**Libraries and modules create loggers; only the application's entry point configures them.**

```python
import logging
import sys

# In every module:
logger = logging.getLogger("shop.orders")      # normally __name__


def place_order(order_id):
    # Lazy formatting: the text is built only if the message is shown.
    logger.debug("validating order %s", order_id)
    logger.info("order %s accepted", order_id)


# Only in main():
def configure_logging(level="INFO"):
    logging.basicConfig(
        level=level,
        stream=sys.stdout,
        format="%(levelname)s | %(name)s | %(message)s",
    )


configure_logging()
place_order(7)
```

Output:

```text
INFO | shop.orders | order 7 accepted
```

| Level | Use for | Wakes someone up? |
|---|---|---|
| `DEBUG` | Details for developers | No |
| `INFO` | Normal important events | No |
| `WARNING` | Unexpected, but handled | No |
| `ERROR` | An operation failed | Maybe |
| `CRITICAL` | The service cannot continue | Yes |

### Structured logging

Machines search logs better when every entry is JSON with stable fields:

```text
{"time": "2026-01-31T10:00:00Z", "level": "ERROR", "event": "payment_failed",
 "order_id": 7, "duration_ms": 5012, "request_id": "a1b2"}
```

A **request ID** in every entry makes it possible to follow one request through several services.

---

# 📈 16. Monitoring

**Logging explains a single event; monitoring shows the health of the whole system over time.**

| Pillar | Question | Example tool |
|---|---|---|
| Logs | What exactly happened? | Loki, ELK, CloudWatch |
| Metrics | How much, how many, how fast? | Prometheus, Grafana |
| Traces | Where was the time spent? | OpenTelemetry, Jaeger |

### The four golden signals

```text
Latency     → how long do requests take?
Traffic     → how many requests arrive?
Errors      → how many fail?
Saturation  → how full are CPU, memory, and connections?
```

### Alerts

Alert on what users feel (errors, slow responses), not on every technical detail. An alert that nobody needs to act on trains people to ignore alerts.

---

# 🖌️ 17. Code Formatting

**An automatic formatter rewrites the layout of the code according to fixed rules, which ends all discussions about style.**
Black and `ruff format` are the common choices and produce almost identical results.

```bash
python -m pip install ruff
ruff format .            # rewrite files
ruff format --check .    # only check; used in CI
```

Let the editor format on save. In code review, talk about logic, not about spaces.

---

# 🔎 18. Linting & Static Analysis

**A linter reads code without running it and reports likely bugs, bad style, and suspicious patterns.**

```bash
ruff check .             # find problems
ruff check . --fix       # repair the safe ones
python -m mypy src       # check types
```

| Tool | Finds |
|---|---|
| Ruff | Unused imports, undefined names, style, many bug patterns |
| mypy / Pyright | Type errors |
| Bandit (also in Ruff as `S` rules) | Security problems |
| pip-audit | Dependencies with known vulnerabilities |

### What a linter notices

```python
import json                       # unused import


def add(item, items=[]):          # mutable default argument
    try:
        items.append(item)
    except:                       # bare except
        pass
    return items


print(add(1))
```

Output:

```text
[1]
```

The program runs without errors, but a linter reports three problems.

### Configuration in `pyproject.toml`

```toml
[tool.ruff]
line-length = 88
target-version = "py312"

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP", "S"]

[tool.ruff.lint.per-file-ignores]
"tests/*" = ["S101"]      # assert is normal in tests

[tool.mypy]
strict = true
```

---

# 🪝 19. pre-commit

**`pre-commit` runs the chosen tools automatically before each commit, so that problems never enter the history.**

```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/astral-sh/ruff-pre-commit
    rev: v0.8.0            # use the current release
    hooks:
      - id: ruff
        args: [--fix]
      - id: ruff-format
```

```bash
python -m pip install pre-commit
pre-commit install            # once per clone
pre-commit run --all-files
```

CI must run the same checks, because local hooks can be skipped.

---

# 🌿 20. Git & Code Review

**Small, well-described changes are easier to review, to test, and to undo.**

### Commit messages

```text
Weak:    fix stuff
Better:  Reject negative quantities in checkout

         The API accepted -1 and created a refund.
         Validate the quantity before reserving stock.
```

### Pull request habits

```text
One topic per pull request
Explain why, not only what
Keep it small: a few hundred lines are reviewable, 3,000 are not
Review your own diff first
Never commit secrets, generated files, or large data
```

### Reviewing others

```text
1. Is it correct, including edge cases and errors?
2. Is it secure?
3. Is it tested?
4. Will someone understand it in a year?
5. Style → leave it to the tools
```

---

# 🔧 21. Refactoring

**Refactoring improves the structure of code without changing its behaviour.**
The order is important: tests first, then small steps, running the tests after each one.

| Code smell | Refactoring |
|---|---|
| Long function | Extract function |
| Repeated code | Extract a shared function |
| Deep nesting | Guard clauses |
| Many parameters | Parameter object (dataclass) |
| `if type == ...` chain | Dispatch table or polymorphism |
| Magic number | Named constant |
| Class that does everything | Split by responsibility |
| Unused code | Delete it |

### Example: parameter object

```python
from dataclasses import dataclass


# Before: create_invoice("Alice", "Road 1", "Dhaka", "1207", 100, "BDT")
@dataclass(frozen=True)
class Address:
    street: str
    city: str
    postcode: str


@dataclass(frozen=True)
class Money:
    amount: int
    currency: str


# After: arguments cannot be mixed up, and the objects are reusable.
def create_invoice(customer: str, address: Address, total: Money) -> str:
    return f"{customer}, {address.city}: {total.amount} {total.currency}"


print(create_invoice("Alice", Address("Road 1", "Dhaka", "1207"), Money(100, "BDT")))
```

Output:

```text
Alice, Dhaka: 100 BDT
```

### Rules

```text
Never mix refactoring and new features in one commit
Do not rewrite everything at once
Leave the code a little better than you found it
```

---

# 🧩 22. Reusable Components

**A reusable component has one clear purpose, a small public interface, and no hidden dependencies.**

```text
✅ Receives what it needs as parameters
✅ Returns results or raises documented exceptions
✅ Does not print, does not read global configuration
✅ Hides internal details behind a leading underscore
✅ Is tested and documented

❌ Reads environment variables deep inside
❌ Calls sys.exit()
❌ Configures logging for the whole program
```

### Cohesion and coupling

```text
High cohesion → things that belong together are together
Low coupling  → parts know as little as possible about each other
```

---

# 🏛️ 23. SOLID in Python

| Letter | Principle | In simple words |
|---|---|---|
| S | Single Responsibility | One reason to change |
| O | Open/Closed | Add behaviour without editing working code |
| L | Liskov Substitution | A subclass works wherever the parent works |
| I | Interface Segregation | Small interfaces instead of one huge one |
| D | Dependency Inversion | Depend on an abstraction, not on a concrete class |

### Open/Closed and Dependency Inversion together

```python
from typing import Protocol


class Exporter(Protocol):
    def export(self, rows: list[dict]) -> str: ...


class CsvExporter:
    def export(self, rows):
        header = ",".join(rows[0])
        return "\n".join([header, *(",".join(map(str, row.values())) for row in rows)])


class MarkdownExporter:
    def export(self, rows):
        return "\n".join(f"- {', '.join(map(str, row.values()))}" for row in rows)


# New formats need a new class, but no change here.
def create_report(rows, exporter: Exporter) -> str:
    return exporter.export(rows)


rows = [{"name": "Alice", "age": 21}]
print(create_report(rows, CsvExporter()))
print(create_report(rows, MarkdownExporter()))
```

Output:

```text
name,age
Alice,21
- Alice, 21
```

---

# 🧱 24. Design Patterns

**A design pattern is a named, proven solution to a recurring design problem.**
Python often needs less code than the classic descriptions, because functions are objects. Learn the *problem* each pattern solves; do not search for places to use patterns.

| Pattern | Problem | Pythonic form |
|---|---|---|
| Strategy | Choose an algorithm at runtime | Pass a function |
| Factory | Creation depends on input | Function or `@classmethod` |
| Adapter | An interface does not fit | Small wrapper class |
| Observer | Notify several parts of an event | List of callbacks |
| Decorator | Add behaviour around a call | `@decorator` |
| Repository | Hide storage details | Class with `get()` and `add()` |
| Facade | Simplify a complex subsystem | One module with few functions |
| Singleton | Only one instance | Usually a module-level object |

### Factory

```python
import json


def parse_json(text):
    return json.loads(text)


def parse_lines(text):
    return dict(line.split("=", 1) for line in text.splitlines())


PARSERS = {".json": parse_json, ".env": parse_lines}


# The caller does not need to know which parser exists.
def parser_for(filename):
    suffix = "." + filename.rsplit(".", 1)[-1]
    try:
        return PARSERS[suffix]
    except KeyError:
        raise ValueError(f"unsupported file type: {suffix}") from None


print(parser_for("app.json")('{"debug": true}'))
print(parser_for("local.env")("PORT=8000"))
```

Output:

```text
{'debug': True}
{'PORT': '8000'}
```

### Observer

```python
class EventBus:

    def __init__(self):
        self._handlers = {}

    def subscribe(self, event, handler):
        self._handlers.setdefault(event, []).append(handler)

    def publish(self, event, data):
        for handler in self._handlers.get(event, []):
            handler(data)


bus = EventBus()
bus.subscribe("order_paid", lambda order: print("send receipt", order))
bus.subscribe("order_paid", lambda order: print("update stock", order))

# The order code does not know who is listening.
bus.publish("order_paid", 7)
```

Output:

```text
send receipt 7
update stock 7
```

### Adapter

```python
class OldPrinter:
    def print_text(self, text, copies):
        return f"{text} x{copies}"


# Our application expects an object with send(message).
class PrinterAdapter:
    def __init__(self, printer):
        self._printer = printer

    def send(self, message):
        return self._printer.print_text(message, copies=1)


print(PrinterAdapter(OldPrinter()).send("hello"))
```

Output:

```text
hello x1
```

---

# 💉 25. Dependency Injection

**Dependency injection means that an object receives its collaborators from outside instead of creating them itself.**
In Python this normally needs no framework: pass arguments, and connect everything in `main()`.

```python
# Fixed dependency: cannot be tested without a real mail server.
#
# class Signup:
#     def __init__(self):
#         self.mailer = SmtpMailer("smtp.example.com")


class Signup:
    def __init__(self, mailer):
        self._mailer = mailer

    def register(self, email):
        self._mailer.send(email, "Welcome!")
        return email


class ConsoleMailer:
    def send(self, address, text):
        print(f"to {address}: {text}")


# The "composition root": the only place that knows the concrete classes.
def main():
    signup = Signup(mailer=ConsoleMailer())
    signup.register("a@example.com")


main()
```

Output:

```text
to a@example.com: Welcome!
```

---

# 🏭 26. Production Best Practices

### The twelve-factor ideas that matter most

```text
Configuration comes from the environment
Dependencies are declared and locked
Processes are stateless; state lives in a database or storage
Logs are a stream of events on stdout
Development and production are as similar as possible
```

### Reliability checklist

```text
☐ Timeout on every network call
☐ Retry with backoff for temporary errors
☐ Graceful shutdown: finish the current work, then stop
☐ Health check endpoint
☐ Idempotent jobs: safe to run twice
☐ Limits for input size, memory, and concurrency
☐ Backups that have actually been restored once
☐ A way to roll back a release
```

### Security checklist

```text
☐ Validate all external input
☐ Parameterized SQL
☐ No eval(), exec(), or pickle on untrusted data
☐ No shell=True with user input
☐ Secrets outside the code
☐ Dependencies updated and scanned
☐ Least privilege for every account
☐ No internal details in error messages for users
```

### Graceful shutdown

```python
import signal


class Worker:

    def __init__(self):
        self.running = True

    def stop(self, *_):
        # Only change a flag; finish the current job normally.
        self.running = False

    def run(self, jobs):
        for job in jobs:
            if not self.running:
                print("stopped cleanly")
                break
            print("job", job)
            if job == 2:
                signal.raise_signal(signal.SIGTERM)   # simulate a stop request


worker = Worker()
signal.signal(signal.SIGTERM, worker.stop)
worker.run([1, 2, 3])
```

Output:

```text
job 1
job 2
stopped cleanly
```

---

# 🧪 27. Complete Practical Example

The same feature, first as a quick script and then as professional code.

### Before

```text
import requests
def run():
    d = requests.get("https://api.example.com/orders?key=SECRET123").json()
    t = 0
    for x in d:
        if x["s"] == 2:
            if x["a"] > 0:
                t = t + x["a"] * 1.15
    print(t)
run()
```

```text
Secret in the code and in the URL
No timeout, no status check
Magic values 2 and 1.15
Unclear names, nested conditions
Network, logic, and output mixed → cannot be tested
Runs on import
```

### After

```python
import logging
import os
import sys
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from decimal import Decimal
from enum import IntEnum

logger = logging.getLogger("orders")


class Status(IntEnum):
    OPEN = 1
    PAID = 2


@dataclass(frozen=True)
class Order:
    id: int
    status: Status
    amount: Decimal


@dataclass(frozen=True)
class Settings:
    api_key: str
    vat_rate: Decimal = Decimal("0.15")

    # Never show the key when the object is printed or logged.
    def __repr__(self) -> str:
        return f"Settings(vat_rate={self.vat_rate})"


# Boundary: convert untrusted data once; skip and report bad rows.
def parse_orders(rows: Iterable[dict]) -> list[Order]:
    orders = []

    for row in rows:
        try:
            orders.append(Order(row["id"], Status(row["s"]), Decimal(str(row["a"]))))
        except (KeyError, ValueError) as error:
            logger.warning("skipping invalid order %r: %r", row.get("id"), error)

    return orders


# Pure business rule: easy to test.
def paid_revenue(orders: Iterable[Order], vat_rate: Decimal) -> Decimal:
    net = sum(
        (order.amount for order in orders if order.status is Status.PAID),
        start=Decimal(0),
    )
    return (net * (1 + vat_rate)).quantize(Decimal("0.01"))


# The fetch function is injected: real HTTP in production, a fake in tests.
def run(settings: Settings, fetch: Callable[[str], Iterable[dict]]) -> Decimal:
    orders = parse_orders(fetch(settings.api_key))
    logger.info("loaded %d orders", len(orders))
    return paid_revenue(orders, settings.vat_rate)


def fake_fetch(api_key: str) -> list[dict]:
    return [
        {"id": 1, "s": 2, "a": 100.10},
        {"id": 2, "s": 1, "a": 50},
        {"id": 3, "s": 9, "a": 10},
        {"id": 4, "s": 2, "a": 20},
    ]


def main() -> int:
    logging.basicConfig(level="INFO", stream=sys.stdout, format="%(levelname)s %(message)s")
    settings = Settings(api_key=os.environ.get("ORDERS_API_KEY", "local-demo"))
    print(f"Revenue: {run(settings, fake_fetch)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

Output:

```text
WARNING skipping invalid order 3: ValueError('9 is not a valid Status')
INFO loaded 3 orders
Revenue: 138.12
```

---

# ⚠️ 28. Common Mistakes

```text
❌ Clever code instead of clear code
❌ Abstract base classes for a single implementation
❌ Patterns used because they are famous
❌ A global "utils.py" or "helpers.py" for everything
❌ Configuration read in many different places
❌ Secrets in Git
❌ print() instead of logging in a service
❌ Catching Exception everywhere
❌ Type hints that nobody checks
❌ Refactoring without tests
❌ Huge pull requests
❌ Optimizing before measuring
```

---

# 🌍 29. Real-Life Project Applications

```text
Open source
→ Formatter, linter, tests, and a clear README

Backend service
→ Settings object, structured logs, health checks

Data pipelines
→ Idempotent jobs, validation at the boundary

AI / ML
→ Typed configuration, reproducible experiments

Team work
→ Small pull requests and automated checks

Legacy code
→ Tests first, then step-by-step refactoring
```

---

# 🎤 30. Interview Perspective

### What is clean code?

Code whose purpose and behaviour are obvious to the next reader: good names, small functions, simple control flow, and tests.

### What is the difference between a formatter, a linter, and a type checker?

A formatter changes the layout, a linter finds suspicious patterns, and a type checker finds inconsistent types.

### How do you handle secrets?

Outside the code: environment variables or a secret manager. If one leaks, revoke it first.

### What is dependency injection?

Passing collaborators into an object instead of creating them inside, which makes testing and replacement easy.

### Explain SOLID with one example.

Export formats as classes with the same method: the report code depends on the interface, and new formats need no change in existing code.

### When do you refactor?

Before adding a feature that the current structure makes difficult, when the same change must be made in several places, or when code is hard to understand — always with tests.

### Logs, metrics, or traces?

Logs explain single events, metrics show trends and trigger alerts, and traces show where a request spent its time.

---

# 🧪 31. Final Self-Test — 35 Questions

> **Rule:** Close the notes and answer from memory.

```text
1. What is the purpose of PEP 8?

2. Which naming style is used for functions, classes, and constants?

3. How should a boolean be named?

4. In which order are imports grouped?

5. Why should importing a module not do any work?

6. How do you recognise a function that is too large?

7. What is a guard clause?

8. What is a magic value?

9. What do DRY, KISS, and YAGNI mean?

10. When is duplicated code acceptable?

11. What should a comment explain?

12. What belongs in a docstring?

13. Why must type hints be checked in CI?

14. What is the difference between code and configuration?

15. Which configuration source should win?

16. Why is bool("false") dangerous?

17. Why should settings be validated at start-up?

18. What belongs in .env.example?

19. What do you do when a secret was committed?

20. How should passwords be stored?

21. Where should logging be configured?

22. Which log level would you use for a handled, unexpected situation?

23. What is structured logging?

24. What is the difference between logs, metrics, and traces?

25. What are the four golden signals?

26. What does a formatter do? What does a linter do?

27. What does pre-commit do, and why is CI still necessary?

28. What makes a good commit message?

29. What is refactoring, and what must exist before it?

30. Name four code smells and their refactorings.

31. What do cohesion and coupling mean?

32. Explain each letter of SOLID.

33. Describe the strategy, factory, adapter, and observer patterns.

34. What is a composition root?

35. Name five items of a production checklist.
```

---

# 🏋️ 32. Practice Problems

```text
1. Refactor with guard clauses and named constants:

   def f(u, a):
       if u is not None:
           if u["age"] >= 18:
               if a <= 50000:
                   return True
       return False

2. Write load_port(env) that returns a valid port (1–65535) or
   raises a clear error. The default is 8000.

3. Replace this chain with a dispatch table:
   if kind == "add": ...  elif kind == "sub": ...  elif kind == "mul": ...

4. Write redact(data) that hides the values of secret keys before
   logging, also in nested dictionaries.
```

### Solutions

```python
from operator import add, mul, sub

# 1. Names and early returns.
ADULT_AGE = 18
DAILY_LIMIT = 50_000


def may_withdraw(user, amount):
    if user is None:
        return False
    if user["age"] < ADULT_AGE:
        return False
    return amount <= DAILY_LIMIT


print(may_withdraw({"age": 20}, 100), may_withdraw({"age": 17}, 100), may_withdraw(None, 1))


# 2. Validate and explain.
def load_port(env):
    raw = env.get("PORT", "8000")
    try:
        port = int(raw)
    except ValueError:
        raise ValueError(f"PORT must be a number, got {raw!r}") from None
    if not 1 <= port <= 65535:
        raise ValueError(f"PORT must be between 1 and 65535, got {port}")
    return port


print(load_port({}))
for value in ("abc", "70000"):
    try:
        load_port({"PORT": value})
    except ValueError as error:
        print(error)


# 3. Dispatch table.
OPERATIONS = {"add": add, "sub": sub, "mul": mul}
print(OPERATIONS["mul"](3, 4))


# 4. Recursion handles nested data; the input is not changed.
SECRET_WORDS = ("password", "token", "secret", "key")


def redact(data):
    if not isinstance(data, dict):
        return data
    return {
        name: "***" if any(word in name.lower() for word in SECRET_WORDS) else redact(value)
        for name, value in data.items()
    }


print(redact({"user": "alice", "API_KEY": "x1", "db": {"password": "p", "port": 5432}}))
```

Output:

```text
True False False
8000
PORT must be a number, got 'abc'
PORT must be between 1 and 65535, got 70000
12
{'user': 'alice', 'API_KEY': '***', 'db': {'password': '***', 'port': 5432}}
```

---

# ⚡ 33. Quick Revision

```text
PEP 8
→ One consistent style

NAMING
→ Say what it is or does

GUARD CLAUSE
→ Special cases first

MAGIC VALUE
→ Give it a name

DOCSTRING
→ How to use it

COMMENT
→ Why it is so

CONFIGURATION
→ Outside the code

SECRET
→ Never in Git

LOGGING
→ Configure once, use everywhere

METRICS
→ Health over time

FORMATTER
→ Layout

LINTER
→ Suspicious code

TYPE CHECKER
→ Inconsistent types

REFACTORING
→ Better structure, same behaviour

SOLID
→ Change without breaking

INJECTION
→ Pass dependencies in
```

---

# 🧠 34. Final Mental Model

```text
              Professional Python
                      │
   ┌──────────┬───────┴───────┬──────────────┐
   ↓          ↓               ↓              ↓
Readable   Changeable      Operable        Secure
names      small parts     configuration   validation
style      low coupling    logging         secrets
docs       tests           monitoring      least privilege
types      refactoring     health checks   updates
   │          │               │              │
   └──────────┴───────┬───────┴──────────────┘
                      ↓
         Automated checks in CI keep it so
```

---

# ✅ 35. Chapter Completion Checklist

```text
STYLE
☐ PEP 8
☐ Naming
☐ Import order
☐ Formatter

CLEAN CODE
☐ Small functions
☐ Guard clauses
☐ No magic values
☐ DRY, KISS, YAGNI
☐ Useful comments

DOCUMENTATION
☐ Docstrings
☐ README
☐ Type hints with a checker

CONFIGURATION
☐ Settings object
☐ Environment variables
☐ Secret management

OBSERVABILITY
☐ Loggers and levels
☐ Structured logging
☐ Metrics
☐ Alerts

QUALITY TOOLS
☐ Ruff
☐ mypy or Pyright
☐ pre-commit
☐ CI
☐ Code review

DESIGN
☐ Refactoring
☐ SOLID
☐ Strategy, factory, adapter, observer
☐ Dependency injection

PRODUCTION
☐ Reliability checklist
☐ Security checklist
☐ Graceful shutdown

REVISION
☐ I solved the practice problems.
☐ I can answer the 35 self-test questions.
```

---

# 🚀 Next Chapter

```text
15. Database & API Programming
        ↓
16. Testing & Debugging
        ↓
17. Professional Python Engineering
        ↓
18. Python for Data Engineering
```

> **Detailed learning:** `17_Professional_Python.md`
>
> **Next revision:** `17_Revision_Professional_Python.md`
>
> **Next chapter:** `18_Data_Engineering_Python.md`

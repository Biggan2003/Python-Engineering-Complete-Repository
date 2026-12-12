# 🐍 Python Engineering — 16. Testing & Debugging

> **Purpose:** Learn to prove that code works, to keep it working while it changes, and to find the cause of a failure systematically.
>
> This chapter moves from testing fundamentals, assertions, `unittest`, `pytest`, fixtures, and mocking to reading tracebacks, debugging strategies, `pdb`, and logging-based debugging.
>
> **Important:** A test does not prove that a program has no bugs. It proves that specific behaviour is correct today and warns you when that behaviour changes tomorrow.

---

# 🗺️ Chapter Roadmap

```text
16. Testing & Debugging
│
├── 01. Testing Fundamentals
│   ├── Why Test?
│   ├── Assertions
│   ├── Arrange – Act – Assert
│   ├── Kinds of Tests
│   └── What to Test
│
├── 02. unittest
│   ├── Test Cases
│   ├── Assertion Methods
│   ├── Setup & Teardown
│   └── Test Suites
│
├── 03. pytest
│   ├── Basic Tests
│   ├── Testing Exceptions
│   ├── Parametrization
│   ├── Fixtures
│   ├── Built-in Fixtures
│   └── Markers
│
├── 04. Isolation
│   ├── Test Doubles
│   ├── Mocking
│   ├── monkeypatch
│   ├── Design for Testability
│   └── Coverage
│
├── 05. Debugging
│   ├── Reading Tracebacks
│   ├── Debugging Strategies
│   ├── print() Debugging
│   ├── Breakpoints & pdb
│   ├── Logging-Based Debugging
│   └── Regression Tests
│
└── 06. Engineering Practices
    ├── TDD
    ├── Practical Example
    └── Continuous Integration
```

---

# 🧠 01. Why Do We Test?

**An automated test is code that runs your code and checks that the result is what you expect.**
Manual checking works once. Automated tests repeat the same check in seconds, every time anything changes.
The biggest benefit is confidence: you can refactor, upgrade a library, or fix a bug and know immediately whether something else broke.

```text
Correctness
→ The behaviour matches the requirement

Regression safety
→ Old features keep working

Documentation
→ Tests show how the code is meant to be used

Design feedback
→ Code that is hard to test is usually badly structured
```

---

# ✅ 02. Assertions

**An assertion states a condition that must be true; if it is false, Python raises `AssertionError`.**
Assertions are the heart of every test: run something, then assert something about the result.

```python
def add(a, b):
    return a + b


assert add(2, 3) == 5

try:
    assert add(2, 2) == 5, "2 + 2 should be 4"
except AssertionError as error:
    print("failed:", error)
```

Output:

```text
failed: 2 + 2 should be 4
```

### ⚠️ Three traps

```text
assert (x == 1, "message")  → a non-empty tuple is always true
assert 0.1 + 0.2 == 0.3     → False; use math.isclose or pytest.approx
python -O                   → removes assert statements
```

Because of the last point, use `assert` in tests and for internal checks, but never to validate user input (chapter 07).

---

# 🧱 03. Arrange – Act – Assert

**A readable test has three parts: prepare the data, perform one action, and check the result.**

```python
class Cart:
    def __init__(self):
        self.items = {}

    def add(self, name, price, quantity=1):
        self.items[name] = (price, quantity)

    @property
    def total(self):
        return sum(price * quantity for price, quantity in self.items.values())


def test_total_includes_quantity():
    # Arrange: prepare the situation.
    cart = Cart()
    cart.add("pen", price=10, quantity=3)

    # Act: perform the behaviour being tested.
    total = cart.total

    # Assert: check the observable result.
    assert total == 30


test_total_includes_quantity()
print("passed")
```

Output:

```text
passed
```

### Properties of a good test

```text
Fast          → runs in milliseconds
Independent   → does not depend on other tests or their order
Repeatable    → same result on every machine, every day
Self-checking → passes or fails without a human reading output
Focused       → one behaviour, one reason to fail
```

---

# 🔺 04. Kinds of Tests

**Tests differ in how much of the system they run at once.**

```text
            ╱╲
           ╱E2E╲            few, slow, realistic
          ╱──────╲
         ╱ Integra-╲        some
        ╱   tion    ╲
       ╱─────────────╲
      ╱     Unit      ╲     many, fast, precise
     ╱─────────────────╲
```

| Kind | Checks | Example |
|---|---|---|
| Unit | One function or class alone | `calculate_tax()` returns the right value |
| Integration | Several real parts together | Repository with a real SQLite database |
| End-to-end (E2E) | The whole system as a user sees it | Register, log in, place an order |
| Regression | A bug that was fixed stays fixed | Empty cart no longer crashes |
| Smoke | The most basic function works | The service starts and `/health` answers |

### Best Practice

Write many unit tests, fewer integration tests, and only a few end-to-end tests. A failing unit test points directly at the cause; a failing end-to-end test only says "something is wrong".

---

# 🎯 05. What Should You Test?

**Test behaviour that matters and the places where errors are likely, not every line for its own sake.**

```text
Normal case      → typical valid input
Boundaries       → 0, 1, maximum, just below, just above
Empty input      → "", [], {}, None
Invalid input    → the correct exception is raised
Important rules  → money, permissions, data loss
Fixed bugs       → one test for each bug
```

### Example: rule "free delivery from 500"

| Input | Why |
|---|---|
| 499 | Just below the limit |
| 500 | Exactly the limit |
| 501 | Just above the limit |
| 0 | Empty order |
| −1 | Invalid |

### What not to test

```text
Python itself or third-party libraries
Trivial attribute access
Private implementation details that may change
```

---

# 🧪 06. `unittest` — Test Cases

**`unittest` is the testing framework in the standard library; tests are methods of a class that inherits from `TestCase`.**
Method names must start with `test`. Each test method runs on a **new** instance of the class.

```python
# test_calculator_unittest.py
import unittest


def divide(a, b):
    if b == 0:
        raise ValueError("b must not be zero")
    return a / b


class DivideTests(unittest.TestCase):

    def test_divides_numbers(self):
        self.assertEqual(divide(10, 2), 5)

    def test_result_can_be_a_fraction(self):
        self.assertAlmostEqual(divide(1, 3), 0.3333, places=4)

    def test_zero_is_rejected(self):
        with self.assertRaises(ValueError) as context:
            divide(1, 0)

        self.assertIn("zero", str(context.exception))


if __name__ == "__main__":
    unittest.main()
```

Run:

```bash
python -m unittest test_calculator_unittest.py -v
```

Example output:

```text
test_divides_numbers ... ok
test_result_can_be_a_fraction ... ok
test_zero_is_rejected ... ok

Ran 3 tests in 0.001s

OK
```

### Common assertion methods

| Method | Checks |
|---|---|
| `assertEqual(a, b)` | `a == b` |
| `assertTrue(x)` / `assertFalse(x)` | Truthiness |
| `assertIs(a, b)` / `assertIsNone(x)` | Identity |
| `assertIn(item, container)` | Membership |
| `assertAlmostEqual(a, b)` | Floats |
| `assertRaises(Error)` | An exception is raised |

---

# 🔧 07. Setup & Teardown

**`setUp()` runs before every test method and `tearDown()` after it, so each test starts from a clean state.**

```python
# test_setup_unittest.py
import sqlite3
import unittest


class UserTableTests(unittest.TestCase):

    def setUp(self):
        self.connection = sqlite3.connect(":memory:")
        # addCleanup runs even if the rest of setUp fails.
        self.addCleanup(self.connection.close)
        self.connection.execute("CREATE TABLE users (name TEXT)")

    def test_starts_empty(self):
        rows = self.connection.execute("SELECT * FROM users").fetchall()
        self.assertEqual(rows, [])

    def test_insert(self):
        self.connection.execute("INSERT INTO users VALUES ('Alice')")
        count = self.connection.execute("SELECT COUNT(*) FROM users").fetchone()[0]
        self.assertEqual(count, 1)


if __name__ == "__main__":
    unittest.main()
```

| Method | Runs |
|---|---|
| `setUp()` / `tearDown()` | Around every test |
| `setUpClass()` / `tearDownClass()` | Once per class |
| `setUpModule()` / `tearDownModule()` | Once per file |

---

# 📚 08. Test Cases & Test Suites

**A test case is one check, a test suite is a collection of test cases, and a test runner executes them and reports the result.**
Modern runners find tests automatically, which is called **test discovery**, so you rarely build suites by hand.

```bash
python -m unittest discover -s tests        # standard library
python -m pytest                            # pytest (also runs unittest tests)
```

```text
tests/
├── test_cart.py        ← file name starts with test_
│   ├── test_add_item   ← function name starts with test_
│   └── test_total
└── test_user.py
```

---

# 🚀 09. pytest Basics

**pytest is the most popular Python testing tool because tests are plain functions with plain `assert` statements.**
When an assertion fails, pytest shows the actual values, so special assertion methods are unnecessary.
Install it with `python -m pip install pytest`.

```python
# pricing.py
def final_price(price, discount=0):
    """Return the price after a discount in percent."""
    if not 0 <= discount <= 100:
        raise ValueError(f"invalid discount: {discount}")

    return round(price * (100 - discount) / 100, 2)
```

```python
# test_pricing.py
import pytest

from pricing import final_price


def test_no_discount_keeps_the_price():
    assert final_price(80) == 80


def test_discount_reduces_the_price():
    assert final_price(200, discount=25) == 150


def test_float_results_are_compared_approximately():
    assert final_price(0.3, discount=10) == pytest.approx(0.27)


def test_invalid_discount_is_rejected():
    # match is a regular expression searched in the message.
    with pytest.raises(ValueError, match="invalid discount"):
        final_price(100, discount=120)
```

Run:

```bash
python -m pytest
```

Example output:

```text
test_pricing.py ....                                    [100%]

4 passed in 0.02s
```

### What a failure looks like

```text
    def test_discount_reduces_the_price():
>       assert final_price(200, discount=25) == 15
E       assert 150.0 == 15
E        +  where 150.0 = final_price(200, discount=25)
```

### Useful options

| Command | Effect |
|---|---|
| `pytest -v` | One line per test |
| `pytest -x` | Stop at the first failure |
| `pytest -k "price and not invalid"` | Select by name |
| `pytest --lf` | Run only the tests that failed last time |
| `pytest -s` | Show `print()` output |
| `pytest --durations=5` | Show the slowest tests |
| `pytest tests/test_cart.py::test_total` | Run one test |

---

# 🔢 10. Parametrization

**`@pytest.mark.parametrize` runs one test function with many inputs and reports each one separately.**
It replaces copied tests and loops. With a loop, the first failure would hide the others.

```python
# test_delivery.py
import pytest


def delivery_fee(total):
    if total < 0:
        raise ValueError("negative total")
    return 0 if total >= 500 else 60


@pytest.mark.parametrize(
    ("total", "expected"),
    [
        (0, 60),
        (499, 60),
        (500, 0),
        (501, 0),
    ],
)
def test_delivery_fee(total, expected):
    assert delivery_fee(total) == expected


@pytest.mark.parametrize("total", [-1, -0.01])
def test_negative_totals_are_rejected(total):
    with pytest.raises(ValueError):
        delivery_fee(total)
```

This is reported as **six** tests.

---

# 🧰 11. Fixtures

**A fixture is a function that prepares something a test needs; a test requests it by naming it as a parameter.**
Code before `yield` is the setup, and code after `yield` is the cleanup — exactly like a generator-based context manager.

```python
# test_fixtures.py
import sqlite3

import pytest


@pytest.fixture
def connection():
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE users (name TEXT UNIQUE)")

    yield connection          # the test runs here

    connection.close()        # cleanup, even if the test failed


# Fixtures can use other fixtures.
@pytest.fixture
def connection_with_alice(connection):
    connection.execute("INSERT INTO users VALUES ('Alice')")
    return connection


def count(connection):
    return connection.execute("SELECT COUNT(*) FROM users").fetchone()[0]


def test_new_database_is_empty(connection):
    assert count(connection) == 0


def test_user_exists(connection_with_alice):
    assert count(connection_with_alice) == 1


def test_duplicate_is_rejected(connection_with_alice):
    with pytest.raises(sqlite3.IntegrityError):
        connection_with_alice.execute("INSERT INTO users VALUES ('Alice')")
```

### Scope

| Scope | Created |
|---|---|
| `function` (default) | For every test; best isolation |
| `module` | Once per file |
| `session` | Once per test run, e.g. a Docker database |

Put fixtures that several files need in `tests/conftest.py`; pytest finds them without an import.

---

# 🎁 12. Built-in Fixtures

```python
# test_builtin_fixtures.py
import logging
import os


def save_report(folder, text):
    path = folder / "report.txt"
    path.write_text(text, encoding="utf-8")
    print("saved")
    logging.getLogger("report").warning("report written")
    return path


def test_report(tmp_path, capsys, caplog):
    path = save_report(tmp_path, "hello")          # a fresh temporary folder

    assert path.read_text(encoding="utf-8") == "hello"
    assert capsys.readouterr().out == "saved\n"    # captured print output
    assert "report written" in caplog.text         # captured log messages


def test_environment(monkeypatch):
    # The original value is restored after the test.
    monkeypatch.setenv("APP_ENV", "test")
    assert os.environ["APP_ENV"] == "test"
```

| Fixture | Gives you |
|---|---|
| `tmp_path` | A temporary directory as a `Path` |
| `capsys` | Captured `stdout` and `stderr` |
| `caplog` | Captured log records |
| `monkeypatch` | Temporary changes to attributes, env variables, dictionaries |

---

# 🏷️ 13. Markers

**A marker attaches information to a test, such as "skip it here" or "this one is slow".**

```python
# test_markers.py
import sys

import pytest


@pytest.mark.skipif(sys.platform == "a-strange-system", reason="not supported there")
def test_runs_on_normal_systems():
    assert True


@pytest.mark.xfail(reason="known bug: negative zero is shown", strict=True)
def test_known_bug():
    assert str(-0.0) == "0.0"
```

Custom markers such as `@pytest.mark.slow` should be registered in `pyproject.toml`. Then `pytest -m "not slow"` excludes them.

---

# 🎭 14. Test Doubles

**A test double replaces a real dependency — a network, a clock, a payment service — with something fast and predictable.**

| Double | Meaning |
|---|---|
| Stub | Returns prepared answers |
| Fake | Simple working version, e.g. an in-memory repository |
| Mock | Records how it was used, so that the test can check the calls |
| Spy | Real object whose calls are also recorded |

### A fake is often the clearest solution

```python
class FakeMailer:
    def __init__(self):
        self.sent = []

    def send(self, address, text):
        self.sent.append((address, text))


def register(name, address, mailer):
    mailer.send(address, f"Welcome {name}")
    return {"name": name}


mailer = FakeMailer()
user = register("Alice", "a@example.com", mailer)

assert user == {"name": "Alice"}
assert mailer.sent == [("a@example.com", "Welcome Alice")]
print("passed")
```

Output:

```text
passed
```

No framework was needed, because the dependency is passed in as an argument.

---

# 🃏 15. Mocking

**`unittest.mock.Mock` creates an object that accepts any call, returns what you configure, and remembers how it was used.**

```python
from unittest.mock import Mock

gateway = Mock()
gateway.charge.return_value = {"status": "paid"}


def checkout(gateway, amount):
    return gateway.charge(amount=amount, currency="BDT")["status"]


print(checkout(gateway, 500))

# Check how the dependency was used.
gateway.charge.assert_called_once_with(amount=500, currency="BDT")
print(gateway.charge.call_count)

# side_effect simulates failures or a series of results.
gateway.charge.side_effect = ConnectionError("gateway down")
try:
    checkout(gateway, 500)
except ConnectionError as error:
    print(error)
```

Output:

```text
paid
1
gateway down
```

### `patch()` replaces a name temporarily

```python
# weather.py
import requests


def temperature(city):
    response = requests.get("https://weather.example.com", params={"q": city}, timeout=5)
    response.raise_for_status()
    return response.json()["temp"]
```

```python
# test_weather.py
from unittest.mock import patch

from weather import temperature


def test_temperature():
    # Patch the name where it is USED: in the module weather.
    with patch("weather.requests.get", autospec=True) as fake_get:
        fake_get.return_value.json.return_value = {"temp": 31}

        assert temperature("Dhaka") == 31

    assert fake_get.call_args.kwargs["params"] == {"q": "Dhaka"}
```

### ⚠️ Dangers of mocking

```text
A Mock accepts every attribute, so typos pass unnoticed
   → use autospec=True or Mock(spec=RealClass)
The test may only check that your mocks agree with each other
Too many mocks fix the implementation instead of the behaviour
   → mock only slow, external, or unpredictable things
```

`from weather import x` style imports matter: if a module does `from requests import get`, you must patch `weather.get`, not `requests.get`.

---

# 🩹 16. `monkeypatch`

**pytest's `monkeypatch` fixture replaces attributes or environment variables and restores them automatically after the test.**

```python
# test_monkeypatch.py
import time


def stamp():
    return f"built at {time.time():.0f}"


def test_stamp(monkeypatch):
    # A fixed clock makes the result predictable.
    monkeypatch.setattr(time, "time", lambda: 1000.0)

    assert stamp() == "built at 1000"
```

---

# 🧩 17. Design for Testability

**Code is easy to test when decisions are separated from side effects and dependencies are passed in from outside.**

```python
from datetime import datetime


# Hard to test: hidden clock and printing.
def greet():
    hour = datetime.now().hour
    print("Good morning" if hour < 12 else "Good evening")


# Easy to test: the input is visible and the result is returned.
def greeting(hour):
    return "Good morning" if hour < 12 else "Good evening"


assert greeting(9) == "Good morning"
assert greeting(12) == "Good evening"
print("passed")
```

Output:

```text
passed
```

```text
Pure functions          → test directly
Dependency injection    → pass a fake
Small functions         → fewer combinations
No work at import time  → modules can be imported by tests
```

---

# 📊 18. Coverage

**Coverage measures which lines and branches were executed by the tests.**

```bash
python -m pip install pytest-cov
python -m pytest --cov=src --cov-branch --cov-report=term-missing
```

### Interpreting it

```text
Low coverage   → large parts are certainly untested
High coverage  → lines were executed, NOT that results were checked
```

```python
def is_adult(age):
    return age > 18        # bug: should be >=


# 100 % coverage, but the bug survives.
assert is_adult(30) is True
assert is_adult(5) is False

print(is_adult(18))
```

Output:

```text
False
```

Use coverage to find forgotten areas, not as a goal in itself.

---

# 📜 19. Reading Tracebacks

**A traceback shows the chain of calls that led to an exception. Read it from the bottom up.**

```text
Traceback (most recent call last):
  File "app.py", line 12, in <module>
    main()
  File "app.py", line 9, in main
    print(average([]))
          ^^^^^^^^^^^
  File "app.py", line 5, in average
    return sum(values) / len(values)
           ~~~~~~~~~~~~^~~~~~~~~~~~~
ZeroDivisionError: division by zero
```

### Reading order

```text
1. Last line          → WHAT happened (type and message)
2. Lowest frame       → WHERE it happened
3. Highest frame that
   is YOUR code       → where to start looking
4. Frames above       → HOW the program got there
```

### Chained tracebacks

```text
"The above exception was the direct cause of ..."
     → raise ... from ...; the FIRST traceback is the original cause

"During handling of the above exception, another exception occurred"
     → a new error inside an except block
```

| Error | Usual cause |
|---|---|
| `'NoneType' object has no attribute ...` | A function returned `None` unexpectedly |
| `KeyError` / `IndexError` | Wrong assumption about the data |
| `TypeError: ... missing 1 required positional argument` | Wrong call, or a forgotten `self` |
| `ModuleNotFoundError` | Wrong environment or wrong start directory |
| `RecursionError` | Missing or unreachable base case |

---

# 🕵️ 20. Debugging Strategies

**Debugging is a scientific process: observe, form a hypothesis, test it, and repeat.**
Changing random lines until the error disappears is not debugging, because you do not learn the cause.

```text
      Reproduce the problem reliably
                    ↓
     Read the complete error message
                    ↓
Reduce it to the smallest failing example
                    ↓
   Form one hypothesis about the cause
                    ↓
           Test that hypothesis
                    ↓
      Fix the cause, not the symptom
                    ↓
          Add a regression test
```

### Useful techniques

```text
Divide and conquer
→ Check the data in the middle; the bug is before or after it

Compare
→ What is different between the working and the failing case?

Recent changes
→ git diff and git bisect find the commit that broke it

Question assumptions
→ Print the type and repr(), not what you believe

Explain it aloud
→ Describing the code line by line often reveals the error

Take a break
→ A fresh view is a real technique
```

### The smallest failing example

```python
# 500 rows fail. Which one is responsible?
rows = ["10", "20", " 30", "4O", "50"]


def first_failure(items, function):
    for index, item in enumerate(items):
        try:
            function(item)
        except Exception as error:
            return index, repr(item), error
    return None


print(first_failure(rows, int))
```

Output:

```text
(3, "'4O'", ValueError("invalid literal for int() with base 10: '4O'"))
```

`repr()` made the problem visible: the letter `O` instead of the digit `0`.

---

# 🖨️ 21. `print()` Debugging

**Printing is fast and legitimate for small questions, if you print precisely.**

```python
user = {"name": "Alice ", "age": "21"}

# f"{expression=}" shows the name, and repr() shows hidden spaces.
print(f"{user['name']=}")
print(f"{type(user['age'])=}")
```

Output:

```text
user['name']='Alice '
type(user['age'])=<class 'str'>
```

Remove these lines before committing. Information that is useful permanently belongs in a log message.

---

# 🛑 22. Breakpoints & `pdb`

**A debugger pauses the program, so that you can inspect every variable and execute one line at a time.**
Calling `breakpoint()` starts `pdb`, the debugger in the standard library. Editors such as VS Code and PyCharm offer the same features graphically.

```text
def average(values):
    breakpoint()                 # execution stops here
    return sum(values) / len(values)
```

| Command | Meaning |
|---|---|
| `n` (next) | Run the current line, stay in this function |
| `s` (step) | Enter the function that is called |
| `r` (return) | Run until the current function returns |
| `c` (continue) | Run to the next breakpoint |
| `l` / `ll` | Show the source code |
| `p expr` / `pp expr` | Print / pretty-print a value |
| `w` (where) | Show the call stack |
| `u` / `d` | Move up / down the call stack |
| `b 25, x > 10` | Breakpoint at line 25 with a condition |
| `q` (quit) | Stop the program |

### Other ways to start

```bash
python -m pdb app.py            # run a script under the debugger
python -m pytest --pdb          # open pdb at the failing test
PYTHONBREAKPOINT=0 python app.py  # ignore all breakpoint() calls
```

After a crash in an interactive session, `import pdb; pdb.pm()` opens the debugger **at the moment of the exception** (post-mortem).

### `print()` or debugger?

```text
One value in one place           → print
Unknown cause, many variables    → debugger
Problem only in production       → logging
Timing or concurrency problem    → logging (pausing changes the timing)
```

---

# 🪵 23. Logging-Based Debugging

**Logging records what a program did, so that you can investigate a failure that has already happened on another machine.**
Choose messages that answer: *what happened, to which object, and with what result?*

```python
import logging
import sys

logging.basicConfig(
    level=logging.DEBUG,
    stream=sys.stdout,
    format="%(levelname)-7s %(name)s: %(message)s",
)
logger = logging.getLogger("orders")


def process(order):
    logger.debug("processing order %s with %d items", order["id"], len(order["items"]))

    try:
        average = sum(order["items"]) / len(order["items"])
    except ZeroDivisionError:
        # exc_info would add the traceback; the id makes the line searchable.
        logger.error("order %s has no items", order["id"])
        return None

    logger.info("order %s processed, average %.1f", order["id"], average)
    return average


process({"id": 1, "items": [10, 20]})
process({"id": 2, "items": []})
```

Output:

```text
DEBUG   orders: processing order 1 with 2 items
INFO    orders: order 1 processed, average 15.0
DEBUG   orders: processing order 2 with 0 items
ERROR   orders: order 2 has no items
```

### Good log messages

| Weak | Useful |
|---|---|
| `"error"` | `"payment 812 failed: timeout after 5s"` |
| `"here"` | `"loaded 320 rows from users.csv"` |
| `"data: {...password...}"` | Never log secrets or personal data |

Use `logger.exception("message")` inside `except` to include the traceback.

---

# 🔁 24. Regression Tests

**A regression test reproduces a bug that was found, fails before the fix, and passes after it.**
It guarantees that the same bug can never return unnoticed.

```python
# test_regression.py
def initials(name):
    # Bug report: "initials() crashes for names with two spaces".
    # Old code used name.split(" "), which produced an empty string.
    return "".join(part[0].upper() for part in name.split())


def test_initials_ignore_repeated_spaces():
    assert initials("ada  lovelace") == "AL"
```

```text
       Bug report
           ↓
Write a test that fails
           ↓
      Fix the code
           ↓
    The test passes
           ↓
 Keep the test forever
```

---

# 🔴 25. Test-Driven Development

**In test-driven development (TDD) you write the failing test before the code.**

```text
🔴 Red      → write a small test that fails
🟢 Green    → write the simplest code that passes
🔵 Refactor → improve the code while the tests stay green
```

TDD is most helpful for clear rules, such as parsing, calculations, and bug fixes. It is less useful while you are still exploring an unknown problem.

---

# 🧪 26. Complete Practical Example

The code under test: a small order service with injected dependencies.

```python
# orders.py
from dataclasses import dataclass


class OutOfStock(Exception):
    pass


@dataclass(frozen=True)
class Receipt:
    product: str
    quantity: int
    total: float


class OrderService:

    def __init__(self, stock, prices, notify):
        self._stock = stock          # dict: product → available quantity
        self._prices = prices        # dict: product → price
        self._notify = notify        # function: message → None

    def buy(self, product, quantity):
        if quantity <= 0:
            raise ValueError("quantity must be positive")

        available = self._stock.get(product, 0)
        if available < quantity:
            raise OutOfStock(f"{product}: {available} left")

        self._stock[product] = available - quantity
        receipt = Receipt(product, quantity, self._prices[product] * quantity)

        try:
            self._notify(f"sold {quantity} x {product}")
        except ConnectionError:
            # A failed notification must not cancel the sale.
            pass

        return receipt
```

The tests:

```python
# test_orders.py
from unittest.mock import Mock

import pytest

from orders import OrderService, OutOfStock, Receipt


@pytest.fixture
def stock():
    return {"pen": 5}


@pytest.fixture
def notify():
    return Mock()


@pytest.fixture
def service(stock, notify):
    return OrderService(stock, prices={"pen": 10.0}, notify=notify)


def test_buy_returns_a_receipt(service):
    assert service.buy("pen", 2) == Receipt("pen", 2, 20.0)


def test_buy_reduces_the_stock(service, stock):
    service.buy("pen", 2)

    assert stock["pen"] == 3


def test_the_whole_stock_can_be_bought(service, stock):
    service.buy("pen", 5)

    assert stock["pen"] == 0


@pytest.mark.parametrize("quantity", [0, -1])
def test_invalid_quantity(service, quantity):
    with pytest.raises(ValueError):
        service.buy("pen", quantity)


@pytest.mark.parametrize(("product", "quantity"), [("pen", 6), ("unknown", 1)])
def test_out_of_stock_changes_nothing(service, stock, notify, product, quantity):
    with pytest.raises(OutOfStock):
        service.buy(product, quantity)

    assert stock == {"pen": 5}
    notify.assert_not_called()


def test_notification_is_sent(service, notify):
    service.buy("pen", 1)

    notify.assert_called_once_with("sold 1 x pen")


def test_sale_survives_a_failed_notification(service, stock, notify):
    notify.side_effect = ConnectionError

    service.buy("pen", 1)

    assert stock["pen"] == 4
```

Example output:

```text
test_orders.py .........                                [100%]

9 passed in 0.05s
```

### What to notice

```text
Every test name describes one behaviour
Boundaries are tested (exactly the whole stock)
Failures check that nothing was changed
Only the external notification is mocked
```

---

# 🏭 27. Tests in Continuous Integration

**Continuous integration (CI) runs the tests automatically for every push, so broken code is noticed before it is merged.**

```yaml
# .github/workflows/tests.yml
name: tests
on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix:
        python-version: ["3.12", "3.13"]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
      - run: python -m pip install -e ".[dev]"
      - run: python -m pytest
```

---

# ⚠️ 28. Common Mistakes

```text
❌ Tests that depend on each other or on their order
❌ Tests that use the real network, real time, or real randomness
❌ Several unrelated behaviours in one test
❌ Comparing floats with ==
❌ Mocking the code that should be tested
❌ Patching where a function is defined instead of where it is used
❌ Names such as test_1
❌ Catching the exception inside the test, so that it never fails
❌ A test that has never been seen failing
❌ Fixing a symptom without understanding the cause
❌ Leaving breakpoint() or debug prints in the code
```

### A test that cannot fail

```python
def test_bad():
    try:
        int("x")
        assert False           # AssertionError is an Exception …
    except Exception:
        pass                   # … so every problem is swallowed here


test_bad()
print("always green")
```

Output:

```text
always green
```

Use `pytest.raises(ValueError)` instead.

---

# 🌍 29. Real-Life Project Applications

```text
Backend
→ API routes with a test client and a temporary database

Data engineering
→ Transform functions with small example rows

AI / ML
→ Data checks, shapes, and reproducible seeds

Automation
→ File operations in tmp_path

Libraries
→ The same tests on several Python versions

Production support
→ Logs, reproduction, regression test
```

---

# 🎤 30. Interview Perspective

### Unit vs integration test?

A unit test checks one piece in isolation. An integration test checks that several real pieces work together.

### `unittest` vs `pytest`?

`unittest` is built in and class-based. `pytest` uses plain functions and `assert`, and offers fixtures and parametrization. pytest can also run `unittest` tests.

### What is a fixture?

Reusable setup, and optional cleanup, that a test requests by parameter name.

### Mock vs stub vs fake?

A stub returns prepared data, a fake is a simple working implementation, and a mock also verifies how it was called.

### Where do you patch?

Where the name is looked up, not where the object was originally defined.

### Does 100 % coverage mean no bugs?

No. It only means that every line was executed.

### How do you debug an unknown problem?

Reproduce it, read the error, reduce it, test one hypothesis at a time, fix the cause, and add a regression test.

---

# 🧪 31. Final Self-Test — 35 Questions

> **Rule:** Close the notes and answer from memory.

```text
1. Why are automated tests better than manual checking?

2. What does assert do?

3. Why is assert (x, "message") always true?

4. What are Arrange, Act, and Assert?

5. Name four properties of a good test.

6. What is the difference between unit, integration, and end-to-end tests?

7. What does the test pyramid recommend?

8. Which boundary values would you test for "age 18 or older"?

9. What should you not test?

10. How does unittest find test methods?

11. When do setUp() and tearDown() run?

12. What is a test suite? What is test discovery?

13. Why is pytest shorter than unittest?

14. How do you test that an exception is raised?

15. How do you compare floats in a test?

16. What does parametrize do, and why is it better than a loop?

17. What is a fixture?

18. How does a fixture clean up?

19. What is conftest.py for?

20. What do tmp_path, capsys, and caplog provide?

21. What is the difference between a mock and a fake?

22. What does return_value do? What does side_effect do?

23. Where must a name be patched?

24. Why use autospec?

25. What makes code easy to test?

26. What does coverage measure, and what does it not measure?

27. In which direction do you read a traceback?

28. What does "direct cause" in a chained traceback mean?

29. List the steps of systematic debugging.

30. Why is repr() useful while debugging?

31. What do n, s, c, and w do in pdb?

32. When is logging better than a debugger?

33. What makes a log message useful?

34. What is a regression test?

35. What are the three steps of TDD?
```

---

# 🏋️ 32. Practice Problems

```text
1. Write parametrized tests for is_leap_year(year).
2. The function below has two bugs. Write tests that reveal them,
   then fix it:

   def top(scores, n=3):
       scores.sort(reverse=True)
       return scores[0:n - 1]

3. Test a function that reads a file, using tmp_path.
4. Test that a retry function stops after three failures.
```

### Solutions

```python
# test_solutions.py
from unittest.mock import Mock

import pytest


# 1. One example for every rule.
def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


@pytest.mark.parametrize(
    ("year", "expected"), [(2024, True), (2023, False), (1900, False), (2000, True)]
)
def test_leap_year(year, expected):
    assert is_leap_year(year) is expected


# 2. Bugs: the argument is mutated, and one result is missing.
def top(scores, n=3):
    return sorted(scores, reverse=True)[:n]


def test_top_returns_n_items():
    assert top([1, 5, 3, 4], n=2) == [5, 4]


def test_top_does_not_change_its_argument():
    scores = [1, 2]
    top(scores)
    assert scores == [1, 2]


# 3. A real file in a temporary folder.
def count_lines(path):
    with open(path, encoding="utf-8") as file:
        return sum(1 for _ in file)


def test_count_lines(tmp_path):
    path = tmp_path / "data.txt"
    path.write_text("a\nb\n", encoding="utf-8")
    assert count_lines(path) == 2


# 4. The mock counts the calls.
def retry(function, attempts=3):
    for attempt in range(attempts):
        try:
            return function()
        except ConnectionError:
            if attempt == attempts - 1:
                raise


def test_retry_gives_up_after_three_attempts():
    function = Mock(side_effect=ConnectionError)

    with pytest.raises(ConnectionError):
        retry(function)

    assert function.call_count == 3
```

---

# ⚡ 33. Quick Revision

```text
ASSERT
→ State what must be true

AAA
→ Arrange, act, assert

UNIT
→ One piece, fast

INTEGRATION
→ Real pieces together

FIXTURE
→ Reusable setup and cleanup

PARAMETRIZE
→ One test, many inputs

MOCK
→ Replace and verify a dependency

PATCH
→ Where the name is used

COVERAGE
→ Executed, not verified

TRACEBACK
→ Read from the bottom

PDB
→ Pause and inspect

LOGGING
→ Investigate afterwards

REGRESSION
→ A bug never returns

TDD
→ Red, green, refactor
```

---

# 🧠 34. Final Mental Model

```text
        Write / change code
                │
                ↓
           Run tests ──── green ──→ refactor / commit
                │
               red
                ↓
        Read the traceback
                │
                ↓
       Reproduce and reduce
                │
                ↓
     Hypothesis → check → repeat
      (print · pdb · logging)
                │
                ↓
          Fix the cause
                │
                ↓
       Add a regression test
                │
                └──────→ run tests again
```

---

# ✅ 35. Chapter Completion Checklist

```text
TESTING
☐ Assertions
☐ Arrange, act, assert
☐ Unit, integration, E2E
☐ Boundary values

UNITTEST
☐ TestCase
☐ Assertion methods
☐ setUp() and tearDown()
☐ Discovery

PYTEST
☐ Basic tests
☐ pytest.raises
☐ parametrize
☐ Fixtures
☐ tmp_path, capsys, caplog
☐ Markers

ISOLATION
☐ Fakes
☐ Mock
☐ patch()
☐ monkeypatch
☐ Design for testability
☐ Coverage

DEBUGGING
☐ Tracebacks
☐ Systematic strategy
☐ breakpoint() and pdb
☐ Logging
☐ Regression tests

REVISION
☐ I solved the practice problems.
☐ I can answer the 35 self-test questions.
```

---

# 🚀 Next Chapter

```text
14. Concurrency & Asynchronous Python
        ↓
15. Database & API Programming
        ↓
16. Testing & Debugging
        ↓
17. Professional Python Engineering
```

> **Detailed learning:** `16_Testing_Debugging.md`
>
> **Next revision:** `16_Revision_Testing_Debugging.md`
>
> **Next chapter:** `17_Professional_Python.md`

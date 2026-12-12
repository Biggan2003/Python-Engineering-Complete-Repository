# 🐍 Python Engineering — 16. Revision: Testing & Debugging

> **Purpose:** Quick but concept-rich revision of testing tools and systematic debugging.
>
> Read this file after completing `16_Testing_Debugging.md`.
>
> **Rule:** Understand the concept first, then scan the code.

---

# 🧭 Complete Mental Map

```text
Testing & Debugging
│
├── Testing
│   ├── Assertions
│   ├── Arrange, Act, Assert
│   ├── Kinds of Tests
│   ├── unittest
│   ├── pytest
│   ├── Fixtures
│   ├── Mocking
│   └── Coverage
│
└── Debugging
    ├── Tracebacks
    ├── Strategy
    ├── pdb
    ├── Logging
    └── Regression Tests
```

---

# ✅ 01. Assertions

```text
assert condition, "message"   → AssertionError when false
assert (condition, "message") → always true! (tuple)
python -O                     → removes asserts
```

---

# 🧱 02. Arrange, Act, Assert

```python
def test_sorted_names():
    names = ["b", "a"]          # arrange
    result = sorted(names)      # act
    assert result == ["a", "b"] # assert


test_sorted_names()
```

Good tests are fast, independent, repeatable, and focused.

---

# 🔺 03. Kinds of Tests

| Kind | Scope | Number |
|---|---|---|
| Unit | One function or class | Many |
| Integration | Real parts together | Some |
| End-to-end | Whole system | Few |

Test: normal case, boundaries, empty, invalid, every fixed bug.

---

# 🧪 04. `unittest`

```python
# test_rev_unittest.py
import unittest


class MathTests(unittest.TestCase):
    def setUp(self):
        self.values = [1, 2, 3]

    def test_sum(self):
        self.assertEqual(sum(self.values), 6)

    def test_error(self):
        with self.assertRaises(ZeroDivisionError):
            1 / 0


if __name__ == "__main__":
    unittest.main()
```

---

# 🚀 05. pytest

```python
# test_rev_pytest.py
import pytest


def fee(total):
    if total < 0:
        raise ValueError("negative")
    return 0 if total >= 500 else 60


@pytest.mark.parametrize(("total", "expected"), [(499, 60), (500, 0)])
def test_fee(total, expected):
    assert fee(total) == expected


def test_negative():
    with pytest.raises(ValueError, match="negative"):
        fee(-1)


def test_float():
    assert 0.1 + 0.2 == pytest.approx(0.3)
```

```text
pytest -x      → stop at the first failure
pytest -k name → select by name
pytest --lf    → only last failures
pytest --pdb   → debugger at the failure
```

---

# 🧰 06. Fixtures

```python
# test_rev_fixture.py
import pytest


@pytest.fixture
def data_file(tmp_path):
    path = tmp_path / "data.txt"
    path.write_text("hello", encoding="utf-8")
    yield path
    # cleanup code would go here


def test_read(data_file):
    assert data_file.read_text(encoding="utf-8") == "hello"
```

Built in: `tmp_path`, `capsys`, `caplog`, `monkeypatch`. Shared fixtures: `conftest.py`.

---

# 🃏 07. Mocking

```python
from unittest.mock import Mock

api = Mock()
api.get.return_value = {"id": 1}

print(api.get("/users/1"))               # {'id': 1}
api.get.assert_called_once_with("/users/1")
```

```text
return_value → what the call returns
side_effect  → exception or series of results
patch()      → where the name is USED
autospec     → rejects calls the real object would reject
```

Mock only slow, external, or unpredictable things.

---

# 📊 08. Coverage

Shows executed lines, **not** verified behaviour. Use it to find untested areas.

---

# 📜 09. Tracebacks

```text
Last line       → what happened
Lowest frame    → where
Your own code   → where to start
Frames above    → how it got there
"direct cause"  → the first traceback is the origin
```

---

# 🕵️ 10. Debugging Process

```text
Reproduce → Read → Reduce → Hypothesis → Test → Fix the cause → Regression test
```

---

# 🛑 11. `pdb`

| Command | Meaning |
|---|---|
| `n` | Next line |
| `s` | Step into |
| `c` | Continue |
| `p x` | Print x |
| `w` | Call stack |
| `u` / `d` | Up / down |
| `q` | Quit |

Start with `breakpoint()`, `python -m pdb app.py`, or `pytest --pdb`.

---

# 🪵 12. Logging

```text
Say what happened, to which object, with what result
logger.exception() inside except → includes the traceback
Never log passwords or tokens
```

---

# 🔴 13. TDD

```text
🔴 failing test → 🟢 simplest code → 🔵 refactor
```

---

# 🚫 14. Common Mistakes

```text
❌ Dependent tests
❌ Real network or real clock
❌ float ==
❌ except Exception: pass in a test
❌ Mocking the code under test
❌ Patching the wrong place
❌ Random changes instead of a hypothesis
```

---

# 🎤 15. Interview Quick Fire

```text
Q: Unit or integration test?
A: Isolated piece, or real pieces together.

Q: What is a fixture?
A: Reusable setup and cleanup.

Q: Mock or fake?
A: A mock verifies calls; a fake is a simple working version.

Q: Is 100 % coverage enough?
A: No. Executed is not the same as checked.

Q: How do you handle a bug report?
A: Reproduce it with a failing test, fix it, keep the test.
```

---

# 🧪 16. Final Self-Test

```text
1. Write a test with arrange, act, and assert.

2. Choose boundary values for "1 to 100".

3. Write a parametrized pytest test.

4. Test that a function raises ValueError.

5. Write a fixture with cleanup.

6. Explain tmp_path, capsys, caplog, and monkeypatch.

7. Show return_value and side_effect.

8. Explain where to patch.

9. What are two dangers of mocking?

10. Why can full coverage miss a bug?

11. Read a traceback and name what, where, and how.

12. List the debugging steps.

13. Explain n, s, c, p, and w.

14. When do you use logging instead of a debugger?

15. What is a regression test?

16. Explain red, green, refactor.
```

---

# ⚡ 17. One-Minute Revision

```text
TEST
→ Proof you can repeat

FIXTURE
→ Prepare and clean

PARAMETRIZE
→ Many inputs

MOCK
→ Replace the outside world

TRACEBACK
→ Bottom first

PDB
→ Stop and look

REGRESSION
→ Never again
```

---

# ✅ 18. Chapter Completion Checklist

```text
TESTING & DEBUGGING
☐ assert
☐ AAA
☐ Kinds of tests
☐ unittest
☐ pytest
☐ parametrize
☐ Fixtures
☐ Mocking
☐ Coverage
☐ Tracebacks
☐ pdb
☐ Logging
☐ Regression tests
☐ TDD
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
16. Revision — Testing & Debugging
        ↓
17. Professional Python Engineering
```

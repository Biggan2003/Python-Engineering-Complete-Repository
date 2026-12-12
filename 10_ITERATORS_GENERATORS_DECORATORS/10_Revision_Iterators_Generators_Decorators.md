# 🐍 Python Engineering — 10. Revision: Iterators, Generators & Decorators

> **Purpose:** Quick but concept-rich revision of iteration, lazy evaluation, and decorators.
>
> Read this file after completing `10_Iterators_Generators_Decorators.md`.
>
> **Rule:** Understand the concept first, then scan the code.

---

# 🧭 Complete Mental Map

```text
Iterators, Generators & Decorators
│
├── Iterables
├── Iterator Protocol
├── iter() / next()
├── Custom Iterators
├── Generators
│   ├── yield
│   ├── Generator Expressions
│   ├── yield from
│   └── Lazy Evaluation
│
└── Decorators
    ├── wraps
    ├── Decorators with Arguments
    ├── Stacking
    └── Class-Based
```

---

# 🔁 01. Iterable vs Iterator

| | Iterable | Iterator |
|---|---|---|
| Methods | `__iter__` | `__iter__` + `__next__` |
| Position | No | Yes |
| Reusable | Usually | No |
| Example | `[1, 2]` | `iter([1, 2])` |

Every iterator is iterable; not every iterable is an iterator.

---

# 👉 02. `iter()` and `next()`

```python
iterator = iter("ab")

print(next(iterator))         # a
print(next(iterator))         # b
print(next(iterator, "end"))  # end
```

### A `for` loop is

```text
iter(items) → next() → next() → ... → StopIteration → stop
```

---

# 🏗️ 03. Custom Iteration

Let `__iter__()` be a generator, so that every loop gets a fresh iterator.

```python
class Team:
    def __init__(self, *members):
        self._members = members

    def __iter__(self):
        yield from self._members


team = Team("Alice", "Bob")
print(list(team), list(team))
```

Output:

```text
['Alice', 'Bob'] ['Alice', 'Bob']
```

---

# ⚙️ 04. Generators

```python
def countdown(start):
    while start > 0:
        yield start
        start -= 1


print(list(countdown(3)))  # [3, 2, 1]
```

### Remember

```text
Calling it      → creates a generator; the body does not run
next()          → runs until the next yield
yield           → gives a value and pauses
Function ends   → StopIteration
Exhausted       → create a new generator
```

---

# 🧮 05. Generator Expression

```python
print(sum(n * n for n in range(4)))  # 14
```

```text
[ ... ] → list, stored now
( ... ) → generator, produced later, one pass
```

---

# 💤 06. Lazy Evaluation

| Use a list when | Use a generator when |
|---|---|
| You need `len()` or indexing | Data is huge or endless |
| You loop several times | You loop once |
| You want to inspect values | You stream or pipeline data |

```python
from itertools import count, islice

print(list(islice(count(10, 5), 3)))  # [10, 15, 20]
```

---

# 🪆 07. `yield from`

```python
def flatten(items):
    for item in items:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item


print(list(flatten([1, [2, [3]]])))  # [1, 2, 3]
```

---

# 🎁 08. Decorator Template

Memorize this one; every other decorator is a variation.

```python
from functools import wraps


def decorator(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        # before
        result = function(*args, **kwargs)
        # after
        return result

    return wrapper


@decorator
def add(a, b):
    return a + b


print(add(2, 3), add.__name__)  # 5 add
```

`@decorator` means `add = decorator(add)`.

---

# 🏭 09. Decorator with Arguments

```python
from functools import wraps


def repeat(times):
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            return [function(*args, **kwargs) for _ in range(times)]

        return wrapper

    return decorator


@repeat(2)
def ping():
    return "pong"


print(ping())  # ['pong', 'pong']
```

```text
settings → function → call
```

---

# 🥞 10. Stacking

```text
@a
@b
def f(): ...

f = a(b(f))

Applied: b first, then a
Runs:    a's wrapper first, then b's
```

---

# 🛠️ 11. Common Practical Decorators

| Decorator | Job |
|---|---|
| `timed` | Measure duration with `perf_counter()` |
| `retry` | Repeat temporary failures, re-raise the last one |
| `require_role` | Check permission before the call |
| `cache` | Reuse earlier results |
| `register` | Store the function and return it unchanged |

---

# 🚫 12. Common Mistakes

```text
❌ Iterating the same generator twice
❌ Removing from a list while looping over it
❌ Expecting validation to run when a generator is created
❌ list() on an infinite generator
❌ Wrapper that does not return the result
❌ Decorator that does not return the wrapper
❌ Missing @wraps
❌ @repeat instead of @repeat(3)
```

---

# 🎤 13. Interview Quick Fire

```text
Q: Is a list an iterator?
A: No. It is iterable; iter(list) gives an iterator.

Q: Is a generator an iterator?
A: Yes.

Q: Why use a generator?
A: Low memory, early results, endless data.

Q: What is @wraps for?
A: It keeps the name, docstring, and metadata.

Q: When does decorator code run?
A: The decorator at definition time, the wrapper on every call.
```

---

# 🧪 14. Final Self-Test

```text
1. Explain iterable vs iterator.

2. Simulate a for loop by hand.

3. What does StopIteration signal?

4. Write a custom iterable class.

5. What does calling a generator function do?

6. Compare return and yield.

7. Why is a generator exhausted after one pass?

8. Compare a list comprehension and a generator expression.

9. How would you process a very large file?

10. Explain yield from with nested lists.

11. Write the standard decorator template.

12. Why are *args and **kwargs needed?

13. Why is @wraps important?

14. Write a decorator that accepts an argument.

15. Explain the order of two stacked decorators.

16. Write a retry decorator.
```

---

# ⚡ 15. One-Minute Revision

```text
ITERABLE
→ iter() works

ITERATOR
→ next() works

GENERATOR
→ Pausable function

YIELD
→ Value + pause

LAZY
→ Only when asked

DECORATOR
→ function = decorator(function)

WRAPS
→ Keep identity

FACTORY
→ Settings first
```

---

# ✅ 16. Chapter Completion Checklist

```text
ITERATION
☐ Iterable
☐ Iterator
☐ iter() / next()
☐ StopIteration
☐ Custom iterator

GENERATORS
☐ yield
☐ Generator expression
☐ yield from
☐ Lazy pipelines

DECORATORS
☐ Template
☐ wraps
☐ Arguments
☐ Stacking
☐ Practical decorators
```

---

# 🚀 Next Chapter

```text
08. Standard Library
        ↓
09. Functional Python
        ↓
10. Iterators, Generators & Decorators
        ↓
10. Revision — Iterators, Generators & Decorators
        ↓
11. Memory Management & Python Internals
```

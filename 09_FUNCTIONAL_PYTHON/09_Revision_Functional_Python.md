# 🐍 Python Engineering — 09. Revision: Functional Python

> **Purpose:** Quick but concept-rich revision of Functional Python.
>
> Read this file after completing `09_Functional_Python.md`.
>
> **Rule:** Understand the concept first, then scan the code.

---

# 🧭 Complete Mental Map

```text
Functional Python
│
├── First-Class Functions
├── Higher-Order Functions
├── Pure Functions & Side Effects
├── Immutability
├── lambda
├── map / filter / reduce
├── any / all
├── Closures
├── partial
├── Composition & Pipelines
├── Dispatch Tables
└── Functional Core, Imperative Shell
```

---

# 🥇 01. First-Class Functions

Functions are **objects**. They can be stored, passed, and returned.

```python
def greet(name):
    return f"Hello, {name}"


alias = greet          # no call
print(alias("Alice"))  # Hello, Alice
```

```text
greet    → the function
greet()  → the result of calling it
```

---

# 🏗️ 02. Higher-Order Functions

A function that **takes** or **returns** a function.

```python
def power_of(exponent):
    return lambda number: number ** exponent


square = power_of(2)
print(square(5))  # 25
```

Built-in examples: `sorted(key=)`, `max(key=)`, `map()`, `filter()`.

---

# 💧 03. Pure Functions

Same input → same output, and nothing outside changes.

| Pure | Impure |
|---|---|
| `sorted(items)` | `items.sort()` |
| Uses only its arguments | Reads globals, clock, or files |
| Testable in one line | Needs setup or mocks |

---

# 🧊 04. Immutability

Create a new value instead of changing the old one.

```python
items = [1, 2]
data = {"a": 1}

print([*items, 3])        # [1, 2, 3]
print(data | {"b": 2})    # {'a': 1, 'b': 2}
print(items, data)        # [1, 2] {'a': 1}
```

Frozen dataclass: use `dataclasses.replace(obj, field=value)`.

---

# ⚡ 05. `lambda`

One expression, returned automatically. Best as a short argument.

```python
rows = [("Bob", 95), ("Alice", 95), ("Carl", 80)]

# Score descending, then name ascending.
print(sorted(rows, key=lambda row: (-row[1], row[0])))
```

Output:

```text
[('Alice', 95), ('Bob', 95), ('Carl', 80)]
```

---

# 🗺️ 06. `map()`, `filter()`, `reduce()`

```python
from functools import reduce

numbers = [1, 2, 3, 4]

print(list(map(str, numbers)))                         # ['1', '2', '3', '4']
print(list(filter(lambda n: n % 2 == 0, numbers)))     # [2, 4]
print(reduce(lambda a, b: a * b, numbers, 1))          # 24
```

### Remember

```text
map / filter   → lazy and one-use
filter(None)   → also removes 0 and ""
reduce         → give an initial value
Prefer         → sum, max, any, all, math.prod when they fit
```

---

# ✅ 07. `any()` / `all()`

```python
print(any([0, "", 5]))   # True
print(all([1, "a", 0]))  # False
print(all([]))           # True
```

Both stop early.

---

# 🔐 08. Closures

A function that remembers its enclosing variables.

```python
def make_counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment


counter = make_counter()
print(counter(), counter())  # 1 2
```

⚠️ Closures look variables up **when called** (late binding).

---

# 🔧 09. `partial`

```python
from functools import partial

parse_binary = partial(int, base=2)
print(parse_binary("1010"))  # 10
```

Values are stored immediately, so there is no late-binding trap.

---

# 🔗 10. Composition

```python
from functools import reduce


def pipe(value, *functions):
    return reduce(lambda current, f: f(current), functions, value)


print(pipe("  Hello World ", str.strip, str.lower, str.split))
```

Output:

```text
['hello', 'world']
```

---

# 🧭 11. Dispatch Table

```python
handlers = {"upper": str.upper, "lower": str.lower}

print(handlers["upper"]("python"))  # PYTHON
```

Replaces a long `if / elif` chain of similar branches.

---

# 🏛️ 12. Functional Core, Imperative Shell

```text
Core  → pure decisions and calculations
Shell → files, APIs, database, printing
```

---

# ⚖️ 13. Comprehension or `map()`?

| Situation | Prefer |
|---|---|
| Existing function | `map()` |
| Expression or condition | Comprehension |
| Large data, used once | Generator expression |
| Side effects | `for` loop |

---

# 🚫 14. Common Mistakes

```text
❌ run(task()) instead of run(task)
❌ Reusing an exhausted map / filter object
❌ map(print, items) without consuming it
❌ Nested lambdas nobody can read
❌ Mutating an argument without saying so
```

---

# 🎤 15. Interview Quick Fire

```text
Q: What is a pure function?
A: Same output for the same input, with no side effects.

Q: What is a higher-order function?
A: One that takes or returns a function.

Q: What is a closure?
A: A function plus the variables it remembers.

Q: Why is map() memory-efficient?
A: It produces one result at a time.

Q: Closure or class?
A: Closure for one behaviour; class for several methods or visible state.
```

---

# 🧪 16. Final Self-Test

```text
1. Explain first-class functions with an example.

2. Explain higher-order functions with an example.

3. Give one pure and one impure function.

4. Why does a hidden input make testing harder?

5. How do you update a dictionary without mutation?

6. What can a lambda not do?

7. Why does a map object become empty?

8. What is the danger of filter(None, items)?

9. Trace reduce() over [1, 2, 3] with addition.

10. Why is all([]) True?

11. Explain nonlocal.

12. Explain late binding and two ways to avoid it.

13. When is partial better than a lambda?

14. Write pipe() from memory.

15. Replace an if / elif chain with a dispatch table.

16. Explain functional core, imperative shell.
```

---

# ⚡ 17. One-Minute Revision

```text
PURE
→ Predictable

MAP
→ Transform

FILTER
→ Select

REDUCE
→ Combine

CLOSURE
→ Remember

PARTIAL
→ Pre-fill

COMPOSE
→ Connect

SHELL
→ Keep side effects at the edge
```

---

# ✅ 18. Chapter Completion Checklist

```text
FUNCTIONAL PYTHON
☐ First-class functions
☐ Higher-order functions
☐ Pure functions
☐ Immutability
☐ lambda
☐ map / filter / reduce
☐ any / all
☐ Closures
☐ partial
☐ Composition
☐ Dispatch tables
☐ Functional core, imperative shell
```

---

# 🚀 Next Chapter

```text
07. Exception Handling
        ↓
08. Standard Library
        ↓
09. Functional Python
        ↓
09. Revision — Functional Python
        ↓
10. Iterators, Generators & Decorators
```

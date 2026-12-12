# 🐍 Python Engineering — 12. Revision: Modern Python Features

> **Purpose:** Quick but concept-rich revision of typing, data modelling, and modern syntax.
>
> Read this file after completing `12_Modern_Python.md`.
>
> **Rule:** Understand the concept first, then scan the code.

---

# 🧭 Complete Mental Map

```text
Modern Python
│
├── Type Hints
│   ├── Unions
│   ├── Aliases
│   ├── Generics
│   └── Literal / TypedDict / Protocol
│
├── Data Modelling
│   ├── Dataclasses
│   ├── Enums
│   └── Named Tuples
│
└── Syntax
    ├── match
    ├── Walrus
    ├── Positional-Only / Keyword-Only
    └── f-Strings
```

---

# 🏷️ 01. Type Hints

Documentation that tools can check. **Not enforced at runtime.**

```python
def greet(name: str, times: int = 1) -> str:
    return f"Hi {name}! " * times


print(greet("Alice"))
```

Output:

```text
Hi Alice!
```

| Annotation | Meaning |
|---|---|
| `list[int]` | List of integers |
| `tuple[int, ...]` | Any number of integers |
| `str \| None` | String or missing |
| `Iterable[str]` | Anything loopable |
| `Callable[[int], str]` | Function from int to str |

---

# 🔀 02. Union and Optional

```text
x: int | None         → required, None allowed
x: int | None = None  → may be omitted
```

Check `is not None` before use; the checker then narrows the type.

---

# 🧬 03. Aliases and Generics

```python
type Matrix = list[list[float]]      # 3.12+


def first[T](items: list[T]) -> T:   # 3.12+
    return items[0]


print(first(["a", "b"]))  # a
```

Older versions: `Matrix = list[list[float]]` and `T = TypeVar("T")`.

---

# ❓ 04. `Any` vs `object`

```text
Any    → checking is switched off
object → must be narrowed before use
```

---

# 🗃️ 05. `Literal`, `TypedDict`, `Protocol`

| Tool | Describes |
|---|---|
| `Literal["r", "w"]` | Allowed constant values |
| `TypedDict` | Keys and types of a dictionary (no validation) |
| `Protocol` | Required methods, without inheritance |
| `NewType` | A distinct type over an existing one |

---

# 📦 06. Dataclass

```python
from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class User:
    name: str
    tags: list[str] = field(default_factory=list)

    def __post_init__(self):
        if not self.name:
            raise ValueError("name required")


print(User("Alice"))  # User(name='Alice', tags=[])
```

```text
frozen  → no reassignment
order   → < and > by fields
slots   → less memory
kw_only → keywords required
```

---

# 🚦 07. Enum

```python
from enum import StrEnum


class Role(StrEnum):
    ADMIN = "admin"
    USER = "user"


print(Role("admin") is Role.ADMIN)  # True
print(Role.USER == "user")          # True
print(Role.ADMIN.name)              # ADMIN
```

A plain `Enum` member is **not** equal to its raw value.

---

# 🏷️ 08. Named Tuple

```python
from typing import NamedTuple


class Point(NamedTuple):
    x: int
    y: int


x, y = Point(1, 2)
print(x, Point(1, 2).y)  # 1 2
```

---

# ⚖️ 09. Which Data Type?

```text
Temporary pair        → tuple
Tuple with names      → NamedTuple
Data-holding class    → dataclass
JSON shape            → TypedDict
Untrusted input       → Pydantic
Fixed options         → Enum
```

---

# 🧩 10. `match`

```python
def describe(value):
    match value:
        case {"type": "login", "user": name}:
            return f"login {name}"
        case [first, *rest]:
            return f"first={first}, rest={rest}"
        case int(n) if n > 100:
            return "big"
        case 1 | 2:
            return "small"
        case _:
            return "other"


print(describe({"type": "login", "user": "A"}))  # login A
print(describe([1, 2, 3]))                       # first=1, rest=[2, 3]
print(describe(500))                             # big
print(describe(2))                               # small
```

⚠️ A bare name **captures**; a dotted name compares.

---

# 🦭 11. Walrus

```python
data = [5, 12, 30]

if (count := len(data)) > 2:
    print(f"{count} items")  # 3 items
```

---

# 🔑 12. `/` and `*`

```python
def f(a, /, b, *, c):
    return a + b + c


print(f(1, b=2, c=3))  # 6
```

```text
before /  → position only
after *   → keyword only
```

---

# 🧵 13. f-Strings

```python
value = 1234.567

print(f"{value:,.1f}")   # 1,234.6
print(f"{0.25:.0%}")     # 25%
print(f"{value = }")     # value = 1234.567
```

---

# 🚫 14. Common Mistakes

```text
❌ Expecting hints to validate input
❌ Any everywhere
❌ Mutable dataclass default
❌ Enum member == raw value
❌ Bare name as a constant in case
❌ Syntax newer than the supported Python version
```

---

# 🎤 15. Interview Quick Fire

```text
Q: Are hints enforced?
A: No; checkers and libraries use them.

Q: Protocol vs ABC?
A: Protocol needs matching methods; ABC needs inheritance.

Q: Dataclass vs NamedTuple?
A: Normal class vs immutable tuple with names.

Q: Static vs runtime checking?
A: Static checks code; runtime checks real data.
```

---

# 🧪 16. Final Self-Test

```text
1. What happens when a type hint is wrong at runtime?

2. Why should inputs be general and outputs specific?

3. Explain X | None with and without a default.

4. Write a generic function.

5. Any or object for an unknown value? Why?

6. What does TypedDict not do?

7. When is a Protocol better than an ABC?

8. Write a dataclass with a list field.

9. What is __post_init__ for?

10. Explain frozen, order, slots, and kw_only.

11. When do you use StrEnum?

12. Compare NamedTuple and dataclass.

13. Write a match with a mapping, a sequence, and a guard.

14. Why can a bare name in case be a bug?

15. Give one good use of the walrus operator.

16. Explain / and * in a signature.
```

---

# ⚡ 17. One-Minute Revision

```text
HINTS
→ Checked by tools

GENERIC
→ Keeps the relation between types

PROTOCOL
→ Typed duck typing

DATACLASS
→ Less boilerplate

ENUM
→ Named options

MATCH
→ Shape + binding

:=
→ Assign in an expression

/ and *
→ Control how arguments are passed
```

---

# ✅ 18. Chapter Completion Checklist

```text
MODERN PYTHON
☐ Type hints
☐ Unions
☐ Aliases
☐ Generics
☐ Literal, TypedDict, Protocol
☐ Dataclasses
☐ Enums
☐ Named tuples
☐ match
☐ Walrus
☐ Positional-only and keyword-only
☐ f-strings
```

---

# 🚀 Next Chapter

```text
10. Iterators, Generators & Decorators
        ↓
11. Memory Management & Python Internals
        ↓
12. Modern Python Features
        ↓
12. Revision — Modern Python Features
        ↓
13. Context Managers
```

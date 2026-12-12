# 🐍 Python Engineering — 12. Modern Python Features

> **Purpose:** Learn the features that make modern Python code clearer, safer, and easier to maintain than older styles.
>
> This chapter moves from type hints, generics, and aliases to `TypedDict`, `Literal`, dataclasses, enumerations, named tuples, pattern matching, the walrus operator, and special parameter rules.
>
> **Important:** New syntax is not automatically better. Use a modern feature when it makes the intention clearer. Version notes are given for each feature, because a project can only use what its minimum Python version supports.

---

# 🗺️ Chapter Roadmap

```text
12. Modern Python Features
│
├── 01. Type Hints
│   ├── Type Annotations
│   ├── Collections
│   ├── Union & Optional Types
│   ├── Type Aliases
│   ├── Callable
│   └── Any vs object
│
├── 02. Advanced Typing
│   ├── Generic Types
│   ├── Literal & Final
│   ├── TypedDict
│   ├── Protocol
│   ├── Self
│   └── Type Narrowing
│
├── 03. Data Modelling
│   ├── Dataclasses
│   ├── Enumerations
│   ├── Named Tuples
│   └── Choosing a Data Type
│
├── 04. Modern Syntax
│   ├── Structural Pattern Matching
│   ├── Walrus Operator
│   ├── Positional-Only Arguments
│   ├── Keyword-Only Arguments
│   ├── Modern f-Strings
│   └── Other Useful Syntax
│
└── 05. Engineering Practices
    ├── Runtime vs Static Checking
    ├── Version Compatibility
    └── Practical Example
```

---

# 🏷️ 01. Type Hints & Annotations

**A type hint documents the type that a variable, parameter, or return value is expected to have.**
Python stores hints but does not enforce them while the program runs. Tools such as mypy, Pyright, and your editor read them to find mistakes early.
Hints are most valuable at boundaries: function signatures, class attributes, and public APIs.

```python
def total_price(price: float, quantity: int = 1) -> float:
    return price * quantity


print(total_price(9.5, 2))
print(total_price.__annotations__)

# No runtime error: hints are not enforced.
print(total_price("ab", 2))
```

Output:

```text
19.0
{'price': <class 'float'>, 'quantity': <class 'int'>, 'return': <class 'float'>}
abab
```

A static type checker would report the last call as an error **before** the program runs.

### Why use hints?

```text
Documentation
→ The signature explains itself

Editor support
→ Better completion and refactoring

Early errors
→ Mistakes are found without running the code

Safer changes
→ The checker shows every place affected by a change
```

### Where annotations are usually unnecessary

```python
# The type is obvious; the checker infers it.
count = 0
name = "Alice"

# An empty container needs help.
scores: dict[str, int] = {}
```

---

# 📚 02. Annotating Collections

**Built-in collections accept item types in square brackets since Python 3.9.**
Describe **inputs** with the most general type you can accept and **outputs** with the specific type you return.

```python
from collections.abc import Iterable, Mapping


def average(values: Iterable[float]) -> float:
    # Iterable accepts a list, tuple, set, or generator.
    items = list(values)
    return sum(items) / len(items)


def describe(settings: Mapping[str, int]) -> list[str]:
    return [f"{key}={value}" for key, value in settings.items()]


print(average([1, 2, 3]))
print(average(n for n in (4, 6)))
print(describe({"width": 80}))
```

Output:

```text
2.0
5.0
['width=80']
```

| Annotation | Meaning |
|---|---|
| `list[int]` | List of integers |
| `dict[str, float]` | String keys, float values |
| `set[str]` | Set of strings |
| `tuple[int, str]` | Exactly two items: an int, then a string |
| `tuple[int, ...]` | Any number of integers |
| `Sequence[str]` | Anything ordered and indexable |
| `Iterable[str]` | Anything that can be looped over |

⚠️ A `str` is also a `Sequence[str]` and an `Iterable[str]`, so a checker accepts `"abc"` where you expected a list of strings.

---

# 🔀 03. Union & Optional Types

**A union says that a value may have one of several types; `X | None` says that a value may be missing.**
The `|` syntax is available since Python 3.10. Older code uses `Union[X, Y]` and `Optional[X]`.

```python
def find_user(user_id: int) -> str | None:
    users = {1: "Alice"}
    return users.get(user_id)


def normalize(value: int | str) -> str:
    return str(value).strip()


user = find_user(2)

# The checker forces you to handle the None case before using str methods.
print(user.upper() if user is not None else "not found")
print(normalize(" 5 "), normalize(5))
```

Output:

```text
not found
5 5
```

### ⚠️ `Optional` does not mean "optional argument"

```text
def f(x: int | None)        → x is required, but None is allowed
def f(x: int = 0)           → x may be omitted, but None is not allowed
def f(x: int | None = None) → x may be omitted and may be None
```

---

# 🪪 04. Type Aliases

**A type alias gives a meaningful name to a complex type.**
It removes repetition and documents the meaning of data. Python 3.12 introduced the `type` statement for this purpose.

```python
# Python 3.12+
type UserId = int
type Scores = dict[UserId, list[float]]


def best(scores: Scores) -> UserId:
    return max(scores, key=lambda user_id: max(scores[user_id]))


print(best({1: [50, 70], 2: [90]}))
```

Output:

```text
2
```

For older versions a simple assignment works: `Scores = dict[int, list[float]]`.

### Alias vs `NewType`

An alias is only another name. `NewType` creates a type that the checker treats as **different**, so that two IDs cannot be mixed up.

```python
from typing import NewType

UserId = NewType("UserId", int)
OrderId = NewType("OrderId", int)


def cancel(order_id: OrderId) -> str:
    return f"order {order_id} cancelled"


print(cancel(OrderId(7)))
# cancel(UserId(7))   → a type checker reports an error
```

Output:

```text
order 7 cancelled
```

---

# 📞 05. Annotating Functions: `Callable`

**`Callable[[ArgumentTypes], ReturnType]` describes a function that is passed as a value.**

```python
from collections.abc import Callable


def transform(values: list[int], operation: Callable[[int], int]) -> list[int]:
    return [operation(value) for value in values]


print(transform([1, 2, 3], lambda number: number * 10))
```

Output:

```text
[10, 20, 30]
```

### `None`, `Never`, and generators

```text
-> None                    → returns nothing useful
-> Never                   → never returns (always raises or exits), 3.11+
-> Iterator[int]           → a generator that yields integers
*args: int                 → each positional argument is an int
**kwargs: str              → each keyword value is a str
```

---

# ❓ 06. `Any` vs `object`

**`Any` switches type checking off for a value, while `object` means "could be anything, so check before using it".**
`Any` is contagious: everything derived from it is unchecked too. Use it only at untyped boundaries.

```python
from typing import Any


def risky(value: Any) -> int:
    return value.anything()      # The checker accepts this silently.


def careful(value: object) -> int:
    # The checker demands a test before int operations are allowed.
    if isinstance(value, int):
        return value + 1
    return 0


print(careful(4), careful("x"))
```

Output:

```text
5 0
```

---

# 🧬 07. Generic Types

**A generic function or class works with many types while keeping the relationship between them.**
Without generics, `first(items: list[Any]) -> Any` loses the information that a list of strings gives a string.
Python 3.12 added a short syntax with square brackets; earlier versions use `TypeVar`.

```python
# Python 3.12+
def first[T](items: list[T]) -> T:
    return items[0]


class Stack[T]:

    def __init__(self) -> None:
        self._items: list[T] = []

    def push(self, item: T) -> None:
        self._items.append(item)

    def pop(self) -> T:
        return self._items.pop()


numbers = Stack[int]()
numbers.push(10)

print(first(["a", "b"]), numbers.pop())
```

Output:

```text
a 10
```

### The older syntax

```python
from typing import Generic, TypeVar

T = TypeVar("T")


class Box(Generic[T]):

    def __init__(self, content: T) -> None:
        self.content = content


print(Box[str]("gift").content)
```

Output:

```text
gift
```

### Bounds

A *bound* limits which types are allowed:

```python
def longest[T: (str, list)](a: T, b: T) -> T:
    return a if len(a) >= len(b) else b


print(longest("python", "ai"))
```

Output:

```text
python
```

`T: (str, list)` allows exactly these types (a *constraint*); `T: Sized` would allow any subtype of `Sized` (a *bound*).

---

# 🎯 08. `Literal` and `Final`

**`Literal` restricts a value to specific constants, and `Final` marks a name that must not be reassigned.**
Both are checked by type checkers, not at runtime.

```python
from typing import Final, Literal

MAX_RETRIES: Final = 3

Mode = Literal["read", "write"]


def open_channel(mode: Mode) -> str:
    return f"opened for {mode}"


print(open_channel("read"), MAX_RETRIES)
# open_channel("raed")   → the checker finds the typo
```

Output:

```text
opened for read 3
```

Use `Literal` for a few fixed options in a signature. Use an `Enum` when the options deserve names, methods, or iteration.

---

# 🗃️ 09. `TypedDict`

**A `TypedDict` describes the keys and value types of a dictionary, which is ideal for JSON-like data.**
At runtime it is an ordinary `dict`; only the type checker knows the structure.

```python
from typing import NotRequired, TypedDict


class User(TypedDict):
    id: int
    name: str
    email: NotRequired[str]      # Python 3.11+


user: User = {"id": 1, "name": "Alice"}

print(user["name"], type(user).__name__)
# user["nmae"]  → the checker finds the typo
```

Output:

```text
Alice dict
```

⚠️ `TypedDict` does **not** validate incoming data. For external input use explicit checks or a library such as Pydantic.

---

# 🦆 10. `Protocol` — Structural Typing

**A `Protocol` describes what an object must be able to do, without requiring inheritance.**
It is the typed form of duck typing: any class with matching methods fits. Chapter 05 introduced the idea.

```python
from typing import Protocol


class Notifier(Protocol):
    def send(self, message: str) -> str: ...


class EmailNotifier:                      # no inheritance needed
    def send(self, message: str) -> str:
        return f"email: {message}"


def alert(notifier: Notifier, message: str) -> str:
    return notifier.send(message)


print(alert(EmailNotifier(), "backup finished"))
```

Output:

```text
email: backup finished
```

| ABC | Protocol |
|---|---|
| Requires inheritance | Requires only matching methods |
| Checked at instantiation | Checked by the type checker |
| Good for shared code | Good for decoupling from other libraries |

---

# 🔎 11. Type Narrowing and `Self`

**Narrowing means that a check such as `isinstance()` or `is None` lets the type checker deduce a more precise type.**
`Self` (Python 3.11+) describes methods that return their own instance, including in subclasses.

```python
from typing import Self


class Query:

    def __init__(self) -> None:
        self.parts: list[str] = []

    def where(self, condition: str) -> Self:
        self.parts.append(condition)
        return self                    # allows method chaining

    def build(self) -> str:
        return " AND ".join(self.parts)


def area(value: int | tuple[int, int]) -> int:
    if isinstance(value, int):
        return value * value           # here value is int
    return value[0] * value[1]         # here value is a tuple


print(Query().where("age > 18").where("active").build())
print(area(3), area((2, 5)))
```

Output:

```text
age > 18 AND active
9 10
```

---

# 📦 12. Dataclasses

**`@dataclass` generates `__init__()`, `__repr__()`, and `__eq__()` from annotated fields.**
It is the standard choice for classes that mainly hold data. Chapter 05 introduced it; this section covers the options used in real projects.

```python
from dataclasses import dataclass, field


@dataclass
class Order:
    customer: str
    items: list[str] = field(default_factory=list)   # new list per object
    discount: float = 0.0
    total: float = field(init=False, default=0.0)    # not an __init__ argument

    def __post_init__(self) -> None:
        # Runs after the generated __init__: the place for validation.
        if not 0 <= self.discount < 1:
            raise ValueError("discount must be between 0 and 1")


print(Order("Alice", ["book"]))

try:
    Order("Bob", discount=5)
except ValueError as error:
    print(error)
```

Output:

```text
Order(customer='Alice', items=['book'], discount=0.0, total=0.0)
discount must be between 0 and 1
```

### Important options

| Option | Effect |
|---|---|
| `frozen=True` | Attributes cannot be reassigned; instances become hashable |
| `order=True` | Adds `<`, `<=`, `>`, `>=` by comparing fields in order |
| `slots=True` | Uses `__slots__` (Python 3.10+) |
| `kw_only=True` | All fields must be passed by keyword (Python 3.10+) |

### Helpers

```python
from dataclasses import asdict, dataclass, replace


@dataclass(frozen=True, slots=True, kw_only=True)
class Server:
    host: str
    port: int = 8000


server = Server(host="localhost")

print(asdict(server))
print(replace(server, port=9000))
```

Output:

```text
{'host': 'localhost', 'port': 8000}
Server(host='localhost', port=9000)
```

⚠️ A mutable default such as `items: list = []` raises `ValueError` when the class is defined. Use `default_factory`.

---

# 🚦 13. Enumerations

**An enumeration is a fixed set of named constants.**
It replaces "magic" strings and numbers, so that a typo becomes an immediate error instead of a silent bug.

```python
from enum import Enum, auto


class Status(Enum):
    PENDING = auto()
    PAID = auto()
    SHIPPED = auto()


print(Status.PAID)
print(Status.PAID.name, Status.PAID.value)
print([status.name for status in Status])
print(Status["SHIPPED"], Status(1))
print(Status.PAID is Status.PAID)
```

Output:

```text
Status.PAID
PAID 2
['PENDING', 'PAID', 'SHIPPED']
Status.SHIPPED Status.PENDING
True
```

### `StrEnum` for APIs and databases

`StrEnum` (Python 3.11+) members are real strings, which makes JSON output simple.

```python
import json
from enum import StrEnum


class Role(StrEnum):
    ADMIN = "admin"
    USER = "user"

    @property
    def can_delete(self) -> bool:
        return self is Role.ADMIN


print(json.dumps({"role": Role.ADMIN}))
print(Role("user") == "user", Role.ADMIN.can_delete)

try:
    Role("guest")
except ValueError as error:
    print(error)
```

Output:

```text
{"role": "admin"}
True True
'guest' is not a valid Role
```

| Type | Use when |
|---|---|
| `Enum` | Names matter, values do not |
| `StrEnum` | Values are strings in JSON, URLs, or a database |
| `IntEnum` | Values must behave like integers |
| `Flag` | Several options can be combined with `\|` |

---

# 🏷️ 14. Named Tuples

**A named tuple is an immutable tuple whose fields also have names.**
It stays compatible with code that expects a tuple: unpacking, indexing, and comparison all work.

```python
from typing import NamedTuple


class Point(NamedTuple):
    x: float
    y: float = 0.0

    def distance(self) -> float:
        return (self.x ** 2 + self.y ** 2) ** 0.5


point = Point(3, 4)
x, y = point

print(point, point[0], y)
print(point.distance())
print(point._replace(x=0))
print(point == (3, 4))
```

Output:

```text
Point(x=3, y=4) 3 4
5.0
Point(x=0, y=4)
True
```

⚠️ Equality with any tuple of the same values can be a surprise: `Point(3, 4)` equals an unrelated `Size(3, 4)`. A dataclass compares only with its own class.

---

# ⚖️ 15. Choosing a Data Type

| Need | Best Choice |
|---|---|
| Temporary pair returned from a function | `tuple` |
| Small immutable record, tuple-compatible | `NamedTuple` |
| Class that mainly holds data | `@dataclass` |
| Immutable value object | `@dataclass(frozen=True)` |
| JSON-shaped dictionary | `TypedDict` |
| External data that must be validated | Pydantic model |
| Fixed set of options | `Enum` / `StrEnum` |
| Keys known only at runtime | `dict` |

---

# 🧩 16. Structural Pattern Matching

**`match` compares a value with patterns and can extract parts of it at the same time (Python 3.10+).**
It is much more than a `switch`: it understands the *shape* of sequences, dictionaries, and objects.
Chapter 02 covered the basics; here are the patterns that make it valuable in real programs.

```python
from dataclasses import dataclass


@dataclass
class Click:
    x: int
    y: int


def handle(event):
    match event:
        case {"type": "login", "user": str(name)}:
            return f"welcome {name}"          # mapping pattern + type check
        case {"type": "error", "code": 500 | 502 | 503}:
            return "server problem"           # OR pattern
        case Click(x=0, y=0):
            return "origin"                   # class pattern
        case Click(x=x, y=y) if x == y:
            return "diagonal"                 # guard
        case ["move", *steps]:
            return f"{len(steps)} steps"      # sequence pattern with a rest
        case None:
            return "nothing"
        case _:
            return "unknown"                  # wildcard


print(handle({"type": "login", "user": "Alice", "ip": "10.0.0.1"}))
print(handle({"type": "error", "code": 502}))
print(handle(Click(0, 0)), handle(Click(4, 4)))
print(handle(["move", "up", "left"]))
print(handle(None), handle(3.5))
```

Output:

```text
welcome Alice
server problem
origin diagonal
2 steps
nothing unknown
```

### Important rules

```text
Mapping patterns ignore extra keys.
Sequence patterns must match the whole length unless * is used.
Strings do not match sequence patterns.
A bare name captures; a dotted name (Status.PAID) compares.
Cases are tried from top to bottom; the first match wins.
```

### When not to use it

For two or three simple comparisons, `if / elif` is clearer. For mapping a key to a value or function, use a dictionary.

---

# 🦭 17. Walrus Operator

**The walrus operator `:=` assigns a value as part of an expression (Python 3.8+).**
It avoids computing something twice or writing a separate line just before a loop.

```python
import re

text = "Order 4521 confirmed"

# Assign and test in one step.
if match := re.search(r"\d+", text):
    print(match.group())

# Reuse an intermediate result inside a comprehension.
words = ["  ai ", "", " python "]
print([clean for word in words if (clean := word.strip())])
```

Output:

```text
4521
['ai', 'python']
```

### Reading in chunks

```python
import io

stream = io.StringIO("abcdefg")

while chunk := stream.read(3):
    print(chunk)
```

Output:

```text
abc
def
g
```

⚠️ Use it when it removes real duplication. A normal assignment on its own line is usually easier to read.

---

# 📍 18. Positional-Only Arguments

**Parameters before `/` can be passed only by position (Python 3.8+).**
The parameter name is then not part of your public API, so you can rename it later without breaking callers.

```python
def power(base, exponent, /):
    return base ** exponent


print(power(2, 3))

try:
    power(base=2, exponent=3)
except TypeError as error:
    print("TypeError:", str(error)[:60])
```

Output:

```text
8
TypeError: power() got some positional-only arguments passed as keyword
```

It also allows the same name inside `**kwargs`:

```python
def tag(name, /, **attributes):
    return name, attributes


print(tag("input", name="email"))
```

Output:

```text
('input', {'name': 'email'})
```

---

# 🔑 19. Keyword-Only Arguments

**Parameters after `*` must be passed by keyword.**
Use them for flags and options, because `save(data, True, False)` is impossible to read at the call site.

```python
def save(data, *, overwrite=False, compress=False):
    return f"{data}: overwrite={overwrite}, compress={compress}"


print(save("report", compress=True))

try:
    save("report", True)
except TypeError as error:
    print(error)
```

Output:

```text
report: overwrite=False, compress=True
save() takes 1 positional argument but 2 were given
```

### The complete order

```python
def example(a, /, b, *args, c, d=0, **kwargs):
    return a, b, args, c, d, kwargs


print(example(1, 2, 3, 4, c=5, e=6))
```

Output:

```text
(1, 2, (3, 4), 5, 0, {'e': 6})
```

---

# 🧵 20. Modern f-Strings

**f-strings support debugging output, formatting rules, and, since Python 3.12, unrestricted expressions.**

```python
from datetime import date

price = 1234.5
ratio = 0.256
name = "Alice"

print(f"{price = }")              # name and value, for debugging
print(f"{price:,.2f}")            # thousands separator, 2 decimals
print(f"{ratio:.1%}")             # percentage
print(f"[{name:>8}] [{name:^9}]") # alignment
print(f"{name!r}")                # repr()
print(f"{date(2026, 3, 5):%d %B %Y}")
```

Output:

```text
price = 1234.5
1,234.50
25.6%
[   Alice] [  Alice  ]
'Alice'
05 March 2026
```

Since Python 3.12 the same quote character may be reused inside the braces: `f"{data["key"]}"`. For older versions use different quotes.

---

# ✨ 21. Other Useful Modern Syntax

| Feature | Version | Example |
|---|---|---|
| Dictionary merge | 3.9 | `defaults \| custom` |
| `str.removeprefix()` / `removesuffix()` | 3.9 | `"test_x".removeprefix("test_")` |
| Parenthesized context managers | 3.10 | `with (open(a) as f, open(b) as g):` |
| `zip(strict=True)` | 3.10 | Raises when lengths differ |
| Exception groups, `except*` | 3.11 | Several errors at once |
| `tomllib` | 3.11 | Read TOML files |
| `@override` | 3.12 | Checker confirms that a method overrides |
| `itertools.batched()` | 3.12 | Split into fixed-size tuples |

```python
import tomllib

config = tomllib.loads('[server]\nport = 8000\nhosts = ["a", "b"]')

print(config["server"]["port"], "test_login".removeprefix("test_"))
```

Output:

```text
8000 login
```

---

# 🧪 22. Runtime vs Static Checking

**Static checkers analyse code without running it; runtime validation checks real values while the program runs. A serious project needs both.**

| | Static checker | Runtime validation |
|---|---|---|
| Examples | mypy, Pyright | `isinstance`, Pydantic |
| When | Before running, in editor and CI | While running |
| Finds | Inconsistent code | Bad external data |
| Cost at runtime | None | Some |

```text
Internal code       → rely on type hints + checker
User input, files,
APIs, environment   → validate at runtime
```

```bash
python -m pip install mypy
python -m mypy src
```

### Adding hints to an old project

```text
1. Start with the most used and most broken modules.
2. Annotate public functions first.
3. Run the checker in CI on those files only.
4. Expand gradually; avoid silencing errors with Any.
```

---

# 🧪 23. Complete Practical Example

An order processor that combines most features of this chapter.

```python
from collections.abc import Iterable
from dataclasses import dataclass, field
from enum import StrEnum
from typing import NamedTuple


class Status(StrEnum):
    PAID = "paid"
    PENDING = "pending"


class Line(NamedTuple):
    product: str
    price: float
    quantity: int = 1


@dataclass(frozen=True, slots=True, kw_only=True)
class Order:
    order_id: int
    status: Status
    lines: tuple[Line, ...] = field(default_factory=tuple)

    @property
    def total(self) -> float:
        return sum(line.price * line.quantity for line in self.lines)


# Convert untrusted dictionaries into typed objects at the boundary.
def parse_order(raw: dict[str, object]) -> Order | None:
    match raw:
        case {"id": int(order_id), "status": str(status), "lines": [*lines]}:
            return Order(
                order_id=order_id,
                status=Status(status),
                lines=tuple(Line(*line) for line in lines),
            )
        case _:
            return None


def revenue(orders: Iterable[Order], /, *, status: Status = Status.PAID) -> float:
    return sum(order.total for order in orders if order.status is status)


def main() -> None:
    raw_orders: list[dict[str, object]] = [
        {"id": 1, "status": "paid", "lines": [["book", 12.5, 2], ["pen", 1.5]]},
        {"id": 2, "status": "pending", "lines": [["bag", 40.0]]},
        {"id": "broken", "status": "paid", "lines": []},
    ]

    orders = [order for raw in raw_orders if (order := parse_order(raw))]

    print(f"{len(orders) = }")
    print(f"paid: {revenue(orders):.2f}")
    print(f"pending: {revenue(orders, status=Status.PENDING):.2f}")


if __name__ == "__main__":
    main()
```

Output:

```text
len(orders) = 2
paid: 26.50
pending: 40.00
```

---

# ⚠️ 24. Common Mistakes

```text
❌ Believing that type hints are enforced at runtime
❌ Using Any everywhere, which disables the checker
❌ Confusing X | None with an argument that may be omitted
❌ Using list[int] for a parameter that only needs Iterable[int]
❌ Mutable default in a dataclass instead of default_factory
❌ Expecting TypedDict to validate JSON
❌ Comparing an Enum member with its raw value: Status.PAID == 2 is False
❌ Writing a bare name in a case and expecting a comparison
❌ Using new syntax in a project that must support older versions
```

### `bool` is an `int`

```python
def double(value: int) -> int:
    return value * 2


print(double(True), isinstance(True, int))
```

Output:

```text
2 True
```

Check for `bool` **before** `int` when the difference matters.

---

# 🌍 25. Real-Life Project Applications

```text
FastAPI
→ Type hints define request parsing and documentation

Pydantic
→ Annotated classes validate JSON

Backend
→ Enums for status and roles, dataclasses for domain objects

Data engineering
→ Typed records between pipeline steps

Event processing
→ match on message shape

Large teams
→ Checker in CI prevents broken interfaces
```

---

# 🎤 26. Interview Perspective

### Are type hints enforced?

No. They are stored as annotations and used by tools. Libraries such as Pydantic choose to read and enforce them.

### `Any` vs `object`?

`Any` disables checking; `object` requires you to narrow the type first.

### Dataclass vs named tuple?

A dataclass is a normal class, mutable by default, and compares only with its own type. A named tuple is an immutable tuple and supports indexing and unpacking.

### Why use an `Enum`?

It limits values to named constants, prevents typos, and can be iterated.

### What does `/` mean in a signature?

Parameters before it are positional-only. Parameters after `*` are keyword-only.

### Is `match` the same as `switch`?

No. It matches structure and binds variables, and it has no fall-through.

### What is a `Protocol`?

A description of required methods that any class can satisfy without inheriting.

---

# 🧪 27. Final Self-Test — 35 Questions

> **Rule:** Close the notes and answer from memory.

```text
1. What does a type hint do at runtime?

2. Which tools use type hints?

3. When is an annotation on a variable unnecessary?

4. What is the difference between tuple[int, str] and tuple[int, ...]?

5. Why accept Iterable[int] instead of list[int]?

6. What does str | None mean?

7. Why is Optional a confusing name?

8. How do you write a type alias in Python 3.12?

9. What is the difference between an alias and NewType?

10. How do you annotate a function parameter that receives a function?

11. What is the difference between Any and object?

12. What problem do generics solve?

13. What is the difference between a bound and a constraint?

14. When would you use Literal instead of Enum?

15. What is a TypedDict at runtime?

16. Does TypedDict validate data?

17. What is a Protocol, and how does it differ from an ABC?

18. What is type narrowing?

19. What does Self describe?

20. Which methods does @dataclass generate by default?

21. What is __post_init__ for?

22. Why is default_factory needed?

23. What do frozen, slots, order, and kw_only do?

24. What is an Enum, and why is it better than strings?

25. When is StrEnum convenient?

26. Compare a NamedTuple with a dataclass.

27. How does match treat extra dictionary keys?

28. What is a guard?

29. How do you compare with a constant in a case?

30. When is the walrus operator useful?

31. Why would an API designer use positional-only parameters?

32. Why are keyword-only parameters good for flags?

33. What does f"{value = }" print?

34. What is the difference between static checking and runtime validation?

35. How would you introduce type hints into an old project?
```

---

# 🏋️ 28. Practice Problems

```text
1. Write a frozen dataclass Money(amount, currency) that rejects
   negative amounts and supports + for the same currency.
2. Write a generic function last(items, default) with full type hints.
3. Write parse_command(text) using match for:
   "add <n>", "remove <n>", "quit", anything else.
4. Write an Enum Weekday with a property is_weekend.
5. Define request(url, /, *, timeout=10, retries=0) and explain why
   each marker is there.
```

### Solutions

```python
from dataclasses import dataclass
from enum import IntEnum


# 1. Value object with validation.
@dataclass(frozen=True)
class Money:
    amount: int
    currency: str

    def __post_init__(self) -> None:
        if self.amount < 0:
            raise ValueError("amount must not be negative")

    def __add__(self, other: "Money") -> "Money":
        if not isinstance(other, Money):
            return NotImplemented
        if other.currency != self.currency:
            raise ValueError("currencies differ")
        return Money(self.amount + other.amount, self.currency)


print(Money(5, "BDT") + Money(7, "BDT"))


# 2. The result is an item or the default.
def last[T, D](items: list[T], default: D) -> T | D:
    return items[-1] if items else default


print(last([1, 2], None), last([], "empty"))


# 3. Matching on the shape of the split text.
def parse_command(text: str) -> str:
    match text.split():
        case ["add" | "remove" as action, number] if number.isdigit():
            return f"{action} → {int(number)}"
        case ["quit"]:
            return "bye"
        case _:
            return "unknown command"


print(parse_command("add 5"), parse_command("add x"), parse_command("quit"), sep=", ")


# 4. Enum with behaviour.
class Weekday(IntEnum):
    MONDAY = 1
    SATURDAY = 6
    SUNDAY = 7

    @property
    def is_weekend(self) -> bool:
        return self in (Weekday.SATURDAY, Weekday.SUNDAY)


print(Weekday.SUNDAY.is_weekend, Weekday.MONDAY.is_weekend)


# 5. "/" keeps the name url private; "*" forces readable options.
def request(url, /, *, timeout=10, retries=0):
    return url, timeout, retries


print(request("/users", timeout=3))
```

Output:

```text
Money(amount=12, currency='BDT')
2 empty
add → 5, unknown command, bye
True False
('/users', 3, 0)
```

---

# ⚡ 29. Quick Revision

```text
TYPE HINT
→ Documentation that tools can check

UNION
→ X | Y

OPTIONAL
→ X | None

ALIAS
→ type Name = ...

GENERIC
→ Same code, many types, relation kept

LITERAL
→ Only these constants

TYPEDDICT
→ Shape of a dictionary

PROTOCOL
→ Required behaviour without inheritance

DATACLASS
→ Data class without boilerplate

ENUM
→ Named fixed options

NAMEDTUPLE
→ Tuple with field names

MATCH
→ Compare and unpack structure

WALRUS
→ Assign inside an expression

/
→ Positional-only before it

*
→ Keyword-only after it
```

---

# 🧠 30. Final Mental Model

```text
               Modern Python
                     │
     ┌───────────────┼────────────────┐
     ↓               ↓                ↓
 Describe          Model           Express
 type hints        dataclass       match
 generics          Enum            :=
 Protocol          NamedTuple      /  and  *
 Literal           TypedDict       f-strings
     │               │                │
     └───────────────┼────────────────┘
                     ↓
        Intention is visible in the code
```

---

# ✅ 31. Chapter Completion Checklist

```text
TYPING
☐ Annotations
☐ Collections
☐ Unions and None
☐ Aliases and NewType
☐ Callable
☐ Any vs object
☐ Generics
☐ Literal and Final
☐ TypedDict
☐ Protocol
☐ Narrowing

DATA MODELLING
☐ Dataclass options
☐ Enum and StrEnum
☐ NamedTuple
☐ Choosing the right type

SYNTAX
☐ match patterns and guards
☐ Walrus operator
☐ Positional-only
☐ Keyword-only
☐ f-string formatting

ENGINEERING
☐ Static vs runtime checking
☐ Version compatibility

REVISION
☐ I solved the practice problems.
☐ I can answer the 35 self-test questions.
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
13. Context Managers
```

> **Detailed learning:** `12_Modern_Python.md`
>
> **Next revision:** `12_Revision_Modern_Python.md`
>
> **Next chapter:** `13_Context_Managers.md`

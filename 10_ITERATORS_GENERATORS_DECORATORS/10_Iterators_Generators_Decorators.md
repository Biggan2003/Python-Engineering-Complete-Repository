# 🐍 Python Engineering — 10. Iterators, Generators & Decorators

> **Purpose:** Understand how Python really loops, how to produce data one item at a time, and how to add behaviour to functions without changing their code.
>
> This chapter moves from iterables and the iterator protocol to generators, lazy evaluation, memory-efficient pipelines, and then to decorators, decorator factories, and `functools.wraps`.
>
> **Important:** Iterators and generators control *when* values are produced. Decorators control *what happens around* a function call. Both build directly on closures and first-class functions from chapters 04 and 09.

---

# 🗺️ Chapter Roadmap

```text
10. Iterators, Generators & Decorators
│
├── 01. Iteration
│   ├── Iterable Objects
│   ├── Iterator Protocol
│   ├── iter() & next()
│   └── How a for Loop Works
│
├── 02. Custom Iterators
│   ├── Class-Based Iterator
│   ├── Iterable vs Iterator Class
│   └── Sequence Fallback
│
├── 03. Generators
│   ├── Generator Functions
│   ├── yield
│   ├── Generator State
│   ├── Generator Expressions
│   ├── yield from
│   └── send() / close()
│
├── 04. Lazy Evaluation
│   ├── Memory-Efficient Iteration
│   ├── Infinite Sequences
│   ├── Pipelines
│   └── itertools
│
├── 05. Decorators
│   ├── Function Decorators
│   ├── *args and **kwargs
│   ├── functools.wraps
│   ├── Decorators with Arguments
│   ├── Stacking Decorators
│   ├── Class-Based Decorators
│   └── Practical Decorators
│
└── 06. Engineering Practices
    ├── Common Mistakes
    └── Practical Example
```

---

# 🔁 01. Iterable Objects

**An iterable is any object that can give its items one at a time, which means it can be used in a `for` loop.**
Lists, tuples, strings, sets, dictionaries, files, ranges, and generators are all iterable.
Technically, an object is iterable when `iter(object)` succeeds, because the object knows how to create an *iterator*.
An iterable is the **collection or source**; it does not track a position by itself.

```python
for source in ([1, 2], "AB", {"x": 1}, range(2)):
    print([item for item in source])

try:
    iter(42)
except TypeError as error:
    print(error)
```

Output:

```text
[1, 2]
['A', 'B']
['x']
[0, 1]
'int' object is not iterable
```

### Where iterables are used

```text
for loops
Comprehensions
Unpacking:  a, b = items
list(), tuple(), set(), sum(), max(), sorted()
"".join(items)
in  (membership test)
```

---

# 🧭 02. Iterator Protocol

**An iterator is an object that remembers its position and returns the next item each time it is asked.**
The protocol has two methods: `__next__()` returns the next value, and `__iter__()` returns the iterator itself.
When no items remain, `__next__()` raises `StopIteration`. This is a normal signal, not an error.

| | Iterable | Iterator |
|---|---|---|
| Question it answers | "Can you be looped over?" | "What is the next item?" |
| Required method | `__iter__()` | `__iter__()` and `__next__()` |
| Remembers a position | No | Yes |
| Can be reused | Usually yes | No, one pass only |
| Example | `[1, 2, 3]` | `iter([1, 2, 3])` |

**Every iterator is iterable, but not every iterable is an iterator.**

```python
from collections.abc import Iterable, Iterator

numbers = [1, 2, 3]

print(isinstance(numbers, Iterable), isinstance(numbers, Iterator))
print(isinstance(iter(numbers), Iterable), isinstance(iter(numbers), Iterator))
```

Output:

```text
True False
True True
```

---

# 👉 03. `iter()` and `next()`

**`iter()` asks an iterable for an iterator, and `next()` asks an iterator for one value.**
Using them by hand is rare, but it shows exactly what every loop does.
`next()` accepts a default value that is returned instead of raising `StopIteration`.

```python
iterator = iter(["a", "b"])

print(next(iterator))
print(next(iterator))
print(next(iterator, "no more items"))
```

Output:

```text
a
b
no more items
```

### Practical use: first match

```python
users = [{"id": 1, "admin": False}, {"id": 2, "admin": True}]

# Stops at the first match; returns None when nothing matches.
print(next((user for user in users if user["admin"]), None))
```

Output:

```text
{'id': 2, 'admin': True}
```

### Practical use: skipping a header

```python
lines = iter(["name,age", "Alice,21", "Bob,22"])

next(lines)  # Skip the header row.

for line in lines:
    print(line)
```

Output:

```text
Alice,21
Bob,22
```

---

# 🔬 04. How a `for` Loop Works

**A `for` loop calls `iter()` once, then calls `next()` repeatedly until `StopIteration` is raised.**
Knowing this explains why a generator can be looped only once, and why changing a list while looping over it gives strange results.

```python
items = ["x", "y"]

# This is what "for item in items: print(item)" does.
iterator = iter(items)

while True:
    try:
        item = next(iterator)
    except StopIteration:
        break

    print(item)
```

Output:

```text
x
y
```

```text
      for item in items
              ↓
    iter(items) → iterator
              ↓
next(iterator) → run the body
              ↓
  repeat until StopIteration
              ↓
      loop ends silently
```

---

# 🏗️ 05. Custom Iterators

**A custom iterator is a class that implements `__iter__()` and `__next__()` and stores its own position.**
Writing one by hand teaches the protocol, although in practice a generator is usually shorter.

```python
class Countdown:
    """Iterate from start down to 1."""

    def __init__(self, start):
        self.current = start

    def __iter__(self):
        # An iterator returns itself.
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration

        value = self.current
        self.current -= 1
        return value


countdown = Countdown(3)

print(list(countdown))
print(list(countdown))
```

Output:

```text
[3, 2, 1]
[]
```

The second result is empty because the position is already at the end.

---

# 📦 06. Separating Iterable and Iterator

**A reusable collection should return a *new* iterator from `__iter__()` each time, instead of being its own iterator.**
This is how lists behave, and it allows two independent loops over the same object.
Writing `__iter__()` as a generator method is the simplest correct way.

```python
class Team:

    def __init__(self, *members):
        self._members = list(members)

    def __iter__(self):
        # Every call creates a fresh generator with its own position.
        for member in self._members:
            yield member


team = Team("Alice", "Bob")

print(list(team))
print(list(team))
print([(a, b) for a in team for b in team if a != b])
```

Output:

```text
['Alice', 'Bob']
['Alice', 'Bob']
[('Alice', 'Bob'), ('Bob', 'Alice')]
```

### Design Rule

```text
Collection class → __iter__ returns a new iterator
Iterator class   → __iter__ returns self
```

---

# ⚙️ 07. Generator Functions and `yield`

**A generator function contains `yield`; calling it returns a generator object without running the body.**
Each `next()` runs the body until the next `yield`, hands out the value, and **pauses** with all local variables preserved.
When the function ends, the generator raises `StopIteration` automatically.
A generator is therefore an iterator that Python writes for you.

```python
def countdown(start):
    print("started")

    while start > 0:
        yield start
        start -= 1

    print("finished")


generator = countdown(2)
print("created")

print(next(generator))
print(next(generator))
print(next(generator, "empty"))
```

Output:

```text
created
started
2
1
finished
empty
```

Notice that `created` is printed before `started`: nothing inside the function ran until the first `next()`.

### `return` vs `yield`

| `return` | `yield` |
|---|---|
| Ends the function | Pauses the function |
| Gives one result | Gives many results over time |
| Local variables are lost | Local variables are kept |
| Function runs when called | Body runs when iterated |

---

# 🧊 08. Generator State

**A generator is always in one of four states: created, running, suspended, or closed.**
This explains the most common beginner question: "Why does my generator produce nothing the second time?"

```python
import inspect


def numbers():
    yield 1


generator = numbers()
print(inspect.getgeneratorstate(generator))

next(generator)
print(inspect.getgeneratorstate(generator))

list(generator)
print(inspect.getgeneratorstate(generator))
```

Output:

```text
GEN_CREATED
GEN_SUSPENDED
GEN_CLOSED
```

A closed generator cannot be restarted. Call the generator function again to get a new one.

---

# 🧮 09. Generator Expressions

**A generator expression looks like a list comprehension with parentheses and produces its values lazily.**
Use it when the values are consumed once, especially directly inside `sum()`, `any()`, `max()`, or `join()`.
When it is the only argument, the extra parentheses can be omitted.

```python
numbers = [1, 2, 3, 4]

squares_list = [n * n for n in numbers]
squares_gen = (n * n for n in numbers)

print(squares_list)
print(type(squares_gen).__name__)
print(sum(n * n for n in numbers))
```

Output:

```text
[1, 4, 9, 16]
generator
30
```

### ⚠️ Lazy conditions

The first iterable is evaluated immediately, but everything else is evaluated **when the generator runs**.

```python
limit = 2
small = (n for n in [1, 2, 3, 4] if n <= limit)

limit = 4

print(list(small))
```

Output:

```text
[1, 2, 3, 4]
```

---

# 💤 10. Lazy Evaluation and Memory

**Lazy evaluation means a value is computed only when it is actually needed.**
A list must hold every item at once, while a generator holds only its current state.
For large files or streams this is the difference between a program that works and one that runs out of memory.

```python
import sys

as_list = [n for n in range(1_000_000)]
as_generator = (n for n in range(1_000_000))

# Only the container is measured, not the integers inside it.
print(sys.getsizeof(as_list) > 8_000_000)
print(sys.getsizeof(as_generator) < 1_000)
print(sum(as_list) == sum(as_generator))
```

Output:

```text
True
True
True
```

### Trade-offs

| Need | List | Generator |
|---|---|---|
| Loop several times | ✅ | ❌ |
| `len()`, indexing, slicing | ✅ | ❌ |
| Very large or infinite data | ❌ | ✅ |
| Start work before all data arrives | ❌ | ✅ |
| Easy to inspect while debugging | ✅ | ❌ |

---

# 📂 11. Reading Large Files Lazily

**A file object is an iterator over its lines, so a huge file can be processed with almost constant memory.**
Avoid `read()` and `readlines()` for large files because both load everything at once.

```python
from pathlib import Path

Path("app.log").write_text(
    "INFO start\nERROR disk full\nINFO retry\nERROR timeout\n",
    encoding="utf-8",
)


def read_errors(path):
    # The file stays open only while the generator is being used.
    with open(path, encoding="utf-8") as file:
        for line in file:
            if line.startswith("ERROR"):
                yield line.rstrip("\n")


for error in read_errors("app.log"):
    print(error)
```

Output:

```text
ERROR disk full
ERROR timeout
```

### Processing in batches

```python
from itertools import islice


def batched(iterable, size):
    iterator = iter(iterable)

    while batch := list(islice(iterator, size)):
        yield batch


print(list(batched(range(7), 3)))
```

Output:

```text
[[0, 1, 2], [3, 4, 5], [6]]
```

Python 3.12 added `itertools.batched()`, which does the same job but yields tuples.

---

# ♾️ 12. Infinite Sequences

**A generator can describe an endless sequence because only the requested values are ever produced.**
Always combine an infinite generator with something that stops, such as `islice()`, `zip()`, or `break`.

```python
from itertools import islice


def fibonacci():
    a, b = 0, 1

    while True:
        yield a
        a, b = b, a + b


print(list(islice(fibonacci(), 10)))
```

Output:

```text
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

⚠️ `list(fibonacci())` never finishes and eventually uses all memory.

---

# 🪆 13. `yield from`

**`yield from iterable` passes every item of another iterable through the current generator.**
It replaces a nested loop and is especially useful for recursive structures.

```python
def flatten(items):
    for item in items:
        if isinstance(item, list):
            # Delegate to another generator.
            yield from flatten(item)
        else:
            yield item


print(list(flatten([1, [2, [3, 4]], 5])))
```

Output:

```text
[1, 2, 3, 4, 5]
```

---

# 📨 14. `send()`, `close()`, and Cleanup

**Generators can also receive values through `send()` and can be stopped early through `close()`.**
`send(value)` resumes the generator and makes the paused `yield` expression evaluate to that value.
`close()` raises `GeneratorExit` inside the generator, so `finally` and `with` blocks still run.
These features are advanced; everyday code rarely needs them, but `asyncio` historically grew out of this mechanism.

```python
def running_average():
    total = 0
    count = 0
    average = None

    try:
        while True:
            value = yield average
            total += value
            count += 1
            average = total / count
    finally:
        print("cleaned up")


averager = running_average()
next(averager)  # Run to the first yield before sending.

print(averager.send(10))
print(averager.send(20))
averager.close()
```

Output:

```text
10.0
15.0
cleaned up
```

---

# 🧰 15. `itertools` for Iteration

**`itertools` provides tested, fast building blocks for iterator pipelines.**
Learn what exists, so that you do not rewrite it.

```python
from itertools import accumulate, chain, pairwise, product, takewhile, zip_longest

print(list(chain([1, 2], [3])))
print(list(accumulate([1, 2, 3, 4])))
print(list(pairwise([1, 4, 9])))
print(list(takewhile(lambda n: n < 3, [1, 2, 3, 1])))
print(list(product("AB", [1, 2])))
print(list(zip_longest([1, 2], ["a"], fillvalue="-")))
```

Output:

```text
[1, 2, 3]
[1, 3, 6, 10]
[(1, 4), (4, 9)]
[1, 2]
[('A', 1), ('A', 2), ('B', 1), ('B', 2)]
[(1, 'a'), (2, '-')]
```

---

# 🎁 16. Function Decorators

**A decorator is a function that takes a function, adds behaviour around it, and returns a replacement function.**
It lets you write cross-cutting behaviour such as logging, timing, caching, or permission checks once and reuse it.
The `@name` line above a function is only shorthand for `function = name(function)`.
It is a direct application of higher-order functions and closures.

```python
def announce(function):
    def wrapper():
        print("before")
        function()
        print("after")

    return wrapper


@announce
def say_hello():
    print("hello")


say_hello()
```

Output:

```text
before
hello
after
```

### The same thing without `@`

```python
def say_bye():
    print("bye")


say_bye = announce(say_bye)
say_bye()
```

Output:

```text
before
bye
after
```

### When does it run?

```text
Decoration time → once, when def is executed (usually at import)
Call time       → every time the decorated function is called
```

---

# 📬 17. Accepting Any Arguments

**A general decorator uses `*args` and `**kwargs` so that it works with every function signature, and it must return the original result.**
Forgetting `return` is the most common decorator bug: the decorated function silently returns `None`.

```python
def log_call(function):
    def wrapper(*args, **kwargs):
        print(f"calling {function.__name__}{args} {kwargs}")

        # Pass everything on and keep the result.
        result = function(*args, **kwargs)

        print(f"returned {result}")
        return result

    return wrapper


@log_call
def add(a, b, *, scale=1):
    return (a + b) * scale


print(add(2, 3, scale=10))
```

Output:

```text
calling add(2, 3) {'scale': 10}
returned 50
50
```

---

# 🏷️ 18. `functools.wraps`

**`functools.wraps` copies the original function's name, docstring, and other metadata onto the wrapper.**
Without it, every decorated function appears to be called `wrapper`, which breaks help text, logging, and some frameworks.
It also stores the original function in `__wrapped__`.

```python
from functools import wraps


def plain(function):
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs)

    return wrapper


def proper(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs)

    return wrapper


@plain
def first():
    """First docstring."""


@proper
def second():
    """Second docstring."""


print(first.__name__, first.__doc__)
print(second.__name__, second.__doc__)
```

Output:

```text
wrapper None
second Second docstring.
```

**Rule:** Use `@wraps` in every decorator you write.

---

# 🏭 19. Decorators with Arguments

**A decorator that takes arguments is a *decorator factory*: a function that returns a decorator.**
It needs three levels: the factory receives the settings, the decorator receives the function, and the wrapper receives the call.

```python
from functools import wraps


def repeat(times):                          # 1. receives settings
    def decorator(function):                # 2. receives the function
        @wraps(function)
        def wrapper(*args, **kwargs):       # 3. receives the call
            return [function(*args, **kwargs) for _ in range(times)]

        return wrapper

    return decorator


@repeat(times=3)
def greet(name):
    return f"Hi {name}"


print(greet("Alice"))
```

Output:

```text
['Hi Alice', 'Hi Alice', 'Hi Alice']
```

### Reading it

```text
@repeat(times=3)
       ↓
repeat(times=3) runs first and returns decorator
       ↓
greet = decorator(greet)
```

### Optional arguments

```python
from functools import wraps


def tag(function=None, *, name="p"):
    def decorator(target):
        @wraps(target)
        def wrapper(*args, **kwargs):
            return f"<{name}>{target(*args, **kwargs)}</{name}>"

        return wrapper

    # Used as @tag            → function is given.
    # Used as @tag(name="b")  → function is None.
    return decorator if function is None else decorator(function)


@tag
def plain():
    return "text"


@tag(name="b")
def bold():
    return "text"


print(plain(), bold())
```

Output:

```text
<p>text</p> <b>text</b>
```

---

# 🥞 20. Stacking Decorators

**Several decorators are applied from bottom to top, and their wrappers run from top to bottom.**
The order matters whenever one decorator depends on the effect of another, for example authentication before caching.

```python
from functools import wraps


def bold(function):
    @wraps(function)
    def wrapper():
        return f"<b>{function()}</b>"

    return wrapper


def italic(function):
    @wraps(function)
    def wrapper():
        return f"<i>{function()}</i>"

    return wrapper


@bold
@italic
def text():
    return "Python"


# Equivalent to: text = bold(italic(text))
print(text())
```

Output:

```text
<b><i>Python</i></b>
```

---

# 🧱 21. Class-Based Decorators

**Any callable can be a decorator, so a class with `__call__()` works too and is convenient when the decorator keeps state.**
The instance replaces the function, and its attributes hold the state.

```python
from functools import update_wrapper


class CountCalls:

    def __init__(self, function):
        update_wrapper(self, function)
        self.function = function
        self.calls = 0

    def __call__(self, *args, **kwargs):
        self.calls += 1
        return self.function(*args, **kwargs)


@CountCalls
def ping():
    return "pong"


ping()
ping()
print(ping.calls, ping.__name__)
```

Output:

```text
2 ping
```

⚠️ A decorator written this way does not work on methods without extra code, because the instance does not bind `self`. Use a function decorator for methods.

---

# 🛠️ 22. Useful Practical Decorators

### Timing

```python
from functools import wraps
from time import perf_counter


def timed(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        start = perf_counter()

        try:
            return function(*args, **kwargs)
        finally:
            # finally also measures calls that raise an exception.
            elapsed = perf_counter() - start
            print(f"{function.__name__} took {elapsed:.4f}s")

    return wrapper


@timed
def build():
    return sum(range(100_000))


build()
```

Example output:

```text
build took 0.0015s
```

### Retry

```python
import time
from functools import wraps


def retry(attempts=3, delay=0.0, exceptions=(Exception,)):
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            for attempt in range(1, attempts + 1):
                try:
                    return function(*args, **kwargs)
                except exceptions as error:
                    # Re-raise on the last attempt so failures stay visible.
                    if attempt == attempts:
                        raise
                    print(f"attempt {attempt} failed: {error}")
                    time.sleep(delay)

        return wrapper

    return decorator


responses = iter([ConnectionError("no network"), ConnectionError("timeout"), "data"])


@retry(attempts=3, exceptions=(ConnectionError,))
def download():
    response = next(responses)

    if isinstance(response, Exception):
        raise response

    return response


print(download())
```

Output:

```text
attempt 1 failed: no network
attempt 2 failed: timeout
data
```

Retry only **temporary** failures, and only operations that are safe to repeat.

### Permission check

```python
from functools import wraps


def require_role(role):
    def decorator(function):
        @wraps(function)
        def wrapper(user, *args, **kwargs):
            if role not in user["roles"]:
                raise PermissionError(f"{role} role required")

            return function(user, *args, **kwargs)

        return wrapper

    return decorator


@require_role("admin")
def delete_user(user, user_id):
    return f"deleted {user_id}"


print(delete_user({"roles": ["admin"]}, 7))

try:
    delete_user({"roles": []}, 7)
except PermissionError as error:
    print(error)
```

Output:

```text
deleted 7
admin role required
```

---

# 📚 23. Decorators You Already Use

| Decorator | Purpose |
|---|---|
| `@property` | Attribute access that runs a method |
| `@classmethod` / `@staticmethod` | Change how a method is bound |
| `@dataclass` | Generate class boilerplate (a **class** decorator) |
| `@functools.cache` | Remember results of previous calls |
| `@functools.wraps` | Keep metadata in your own decorators |
| `@contextmanager` | Turn a generator into a context manager (chapter 13) |
| `@pytest.fixture` | Register test setup (chapter 16) |
| `@app.get("/")` | Register a web route in FastAPI |

### Registering without wrapping

A decorator may return the original function unchanged and only **record** it. This is how many frameworks register routes and plugins.

```python
commands = {}


def command(name):
    def decorator(function):
        commands[name] = function
        return function

    return decorator


@command("hello")
def hello():
    return "Hello!"


print(commands["hello"]())
```

Output:

```text
Hello!
```

---

# 🧪 24. Complete Practical Example

A lazy log-processing pipeline with a reusable decorator.

```python
from collections import Counter
from functools import wraps
from pathlib import Path


# Decorator: report how many items a generator produced.
def count_items(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        count = 0

        for item in function(*args, **kwargs):
            count += 1
            yield item

        print(f"[{function.__name__}] {count} items")

    return wrapper


# Step 1: produce raw lines without loading the whole file.
@count_items
def read_lines(path):
    with open(path, encoding="utf-8") as file:
        for line in file:
            yield line.rstrip("\n")


# Step 2: convert text into dictionaries and skip broken lines.
@count_items
def parse(lines):
    for line in lines:
        parts = line.split(" ", 2)

        if len(parts) == 3:
            yield {"time": parts[0], "level": parts[1], "message": parts[2]}


# Step 3: keep only the requested level.
@count_items
def with_level(records, level):
    for record in records:
        if record["level"] == level:
            yield record


def main():
    path = Path("server.log")
    path.write_text(
        "10:00 INFO started\n"
        "10:01 ERROR timeout\n"
        "broken\n"
        "10:02 ERROR timeout\n"
        "10:03 ERROR disk full\n",
        encoding="utf-8",
    )

    errors = with_level(parse(read_lines(path)), "ERROR")

    # Counter pulls one record at a time through all three steps.
    print(Counter(record["message"] for record in errors))


if __name__ == "__main__":
    main()
```

Output:

```text
[read_lines] 5 items
[parse] 4 items
[with_level] 3 items
Counter({'timeout': 2, 'disk full': 1})
```

### Concepts Used

```text
Generator functions
Lazy pipeline
File iteration
Decorator around a generator
functools.wraps
Generator expression
```

---

# ⚠️ 25. Common Mistakes

### 1. Reusing an exhausted generator

```python
squares = (n * n for n in range(3))

print(max(squares))
print(list(squares))
```

Output:

```text
4
[]
```

### 2. Expecting the body to run on call

```python
def validate(value):
    if value < 0:
        raise ValueError("negative")
    yield value


checked = validate(-1)  # No error yet!
print("still fine")

try:
    next(checked)
except ValueError as error:
    print("error:", error)
```

Output:

```text
still fine
error: negative
```

Validate in a normal function that then returns the generator if you need an immediate error.

### 3. Removing items while iterating

```python
numbers = [2, 4, 6, 7]

for number in numbers:
    if number % 2 == 0:
        numbers.remove(number)

print(numbers)
```

Output:

```text
[4, 7]
```

The iterator's index moved on while the list shrank. Build a new list instead: `[n for n in numbers if n % 2]`.

### 4. Decorator mistakes

```text
❌ Forgetting to return the wrapper        → the name becomes None
❌ Forgetting to return the result         → calls return None
❌ Forgetting @wraps                       → metadata is lost
❌ Writing @repeat instead of @repeat(3)   → the function is taken as "times"
❌ Doing heavy work at decoration time     → imports become slow
```

---

# 🌍 26. Real-Life Project Applications

```text
Backend
→ Route registration, authentication, rate limiting

Data engineering
→ Streaming files and API pages in batches

AI / ML
→ Data loaders that yield mini-batches

Automation
→ Walking directories lazily

Testing
→ Fixtures and parametrization

Reliability
→ Retry, timeout, and caching decorators
```

### Paginated API with a generator

```python
# A fake API with two pages, so that the example runs offline.
PAGES = {1: {"items": ["a", "b"], "next": 2}, 2: {"items": ["c"], "next": None}}


def fetch_all(get_page):
    page = 1

    while page is not None:
        response = get_page(page)
        yield from response["items"]
        page = response["next"]


print(list(fetch_all(PAGES.get)))
```

Output:

```text
['a', 'b', 'c']
```

The caller sees one simple stream and never needs to know that pages exist.

---

# 🎤 27. Interview Perspective

### Iterable vs iterator?

An iterable can create an iterator through `__iter__()`. An iterator produces values through `__next__()` and remembers its position.

### What is the difference between a generator and an iterator?

Every generator is an iterator. A generator is created by a function with `yield` or by a generator expression; a general iterator can also be a class that implements the protocol.

### Why are generators memory-efficient?

They keep only the current state and produce values on demand.

### What happens when you call a generator function?

It returns a generator object. The body runs only when the generator is iterated.

### What is a decorator?

A callable that receives a function and returns a replacement, usually a wrapper that adds behaviour.

### Why use `functools.wraps`?

To preserve the original function's name, docstring, and other metadata.

### How does a decorator accept arguments?

Through an extra outer function that receives the arguments and returns the actual decorator.

### In which order do stacked decorators apply?

Bottom to top when decorating; the outermost wrapper runs first when called.

---

# 🧪 28. Final Self-Test — 35 Questions

> **Rule:** Close the notes and answer from memory.

```text
1. What is an iterable?

2. What is an iterator?

3. Which methods form the iterator protocol?

4. What does StopIteration mean?

5. Rewrite a for loop using iter() and next().

6. Why can a list be looped twice but a generator only once?

7. What does next() do with a default value?

8. How do you get the first matching item without a full loop?

9. Why should a collection's __iter__ return a new iterator?

10. What makes a function a generator function?

11. What happens when a generator function is called?

12. What is the difference between return and yield?

13. What happens to local variables at a yield?

14. Name the states of a generator.

15. What is a generator expression?

16. When are its conditions evaluated?

17. What is lazy evaluation?

18. When is a list better than a generator?

19. How do you read a 20 GB file in Python?

20. Why is an infinite generator safe, and when is it not?

21. What does yield from do?

22. What does send() do?

23. What does islice() do?

24. What is a decorator?

25. What does the @ syntax translate to?

26. When does decoration happen?

27. Why do wrappers use *args and **kwargs?

28. What happens if the wrapper does not return the result?

29. What does functools.wraps preserve?

30. Explain the three levels of a decorator factory.

31. In what order do stacked decorators run?

32. When is a class-based decorator useful?

33. Write a retry decorator from memory.

34. Which errors should a retry decorator catch?

35. How can a decorator register a function without wrapping it?
```

---

# 🏋️ 29. Practice Problems

```text
1. Write a generator that yields the even numbers up to a limit.
2. Write unique(iterable) that yields items in order, without repeats,
   and works on an infinite stream.
3. Write sliding_window(iterable, size) that yields tuples.
4. Write @once: the function runs the first time only, and later
   calls return the first result.
5. Write @validate_positive that rejects negative numeric arguments.
```

### Solutions

```python
from collections import deque
from functools import wraps
from itertools import cycle, islice


# 1. Even numbers.
def evens(limit):
    yield from range(0, limit + 1, 2)


print(list(evens(8)))


# 2. Lazy de-duplication.
def unique(iterable):
    seen = set()

    for item in iterable:
        if item not in seen:
            seen.add(item)
            yield item


print(list(islice(unique(cycle("abca")), 3)))


# 3. Sliding window using a bounded deque.
def sliding_window(iterable, size):
    window = deque(maxlen=size)

    for item in iterable:
        window.append(item)
        if len(window) == size:
            yield tuple(window)


print(list(sliding_window([1, 2, 3, 4], 3)))


# 4. Run only once.
def once(function):
    results = []

    @wraps(function)
    def wrapper(*args, **kwargs):
        if not results:
            results.append(function(*args, **kwargs))
        return results[0]

    return wrapper


@once
def connect():
    print("connecting")
    return "connection"


print(connect(), connect())


# 5. Argument validation.
def validate_positive(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        for value in (*args, *kwargs.values()):
            if isinstance(value, (int, float)) and value < 0:
                raise ValueError(f"negative value: {value}")
        return function(*args, **kwargs)

    return wrapper


@validate_positive
def area(width, height):
    return width * height


print(area(2, height=3))
```

Output:

```text
[0, 2, 4, 6, 8]
['a', 'b', 'c']
[(1, 2, 3), (2, 3, 4)]
connecting
connection connection
6
```

---

# ⚡ 30. Quick Revision

```text
ITERABLE
→ Can create an iterator

ITERATOR
→ Remembers position, gives the next item

STOPITERATION
→ Normal end signal

GENERATOR
→ Iterator written with yield

YIELD
→ Give a value and pause

LAZY
→ Compute only when needed

GENERATOR EXPRESSION
→ Lazy comprehension

YIELD FROM
→ Delegate to another iterable

DECORATOR
→ Wrap a function with extra behaviour

WRAPS
→ Keep the original metadata

FACTORY
→ Function that returns a decorator

STACKING
→ Apply bottom-up, run top-down
```

---

# 🧠 31. Final Mental Model

```text
ITERATION                         DECORATION

Iterable                          Original function
   │ iter()                            │ decorator(function)
   ↓                                   ↓
Iterator ──next()──→ value        Wrapper
   │                                   │ before
   │ repeats                           │ call original
   ↓                                   │ after
StopIteration                          ↓
                                  Result returned
```

---

# ✅ 32. Chapter Completion Checklist

```text
ITERATION
☐ Iterable vs iterator
☐ iter() and next()
☐ StopIteration
☐ How a for loop works
☐ Custom iterator class

GENERATORS
☐ Generator function
☐ yield vs return
☐ Generator state
☐ Generator expression
☐ yield from
☐ Infinite generators
☐ Lazy pipelines

DECORATORS
☐ Basic decorator
☐ *args and **kwargs
☐ functools.wraps
☐ Decorator factory
☐ Stacking order
☐ Class-based decorator
☐ Registration decorator

ENGINEERING
☐ Reading large files
☐ Batching
☐ Retry and timing decorators
☐ Common mistakes

REVISION
☐ I solved the practice problems.
☐ I can answer the 35 self-test questions.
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
11. Memory Management & Python Internals
```

> **Detailed learning:** `10_Iterators_Generators_Decorators.md`
>
> **Next revision:** `10_Revision_Iterators_Generators_Decorators.md`
>
> **Next chapter:** `11_Memory_Python_Internals.md`

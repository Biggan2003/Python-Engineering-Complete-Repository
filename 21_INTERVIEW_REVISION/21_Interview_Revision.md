# 🐍 Python Engineering — 21. Python Interview Revision

> **Purpose:** Revise the whole repository in the form in which it will be tested: short questions, precise answers, output puzzles, and real-world scenarios.
>
> This chapter moves from core Python questions to data types, collections, functions, OOP, exceptions, iterators, decorators, internals, concurrency, output-based questions, and scenario discussions.
>
> **Important:** Do not memorize sentences. An interviewer asks "why?" after every answer, and only understanding survives the second question.

---

# 🗺️ Chapter Roadmap

```text
21. Python Interview Revision
│
├── 01. Preparation
│   ├── How Interviews Work
│   └── How to Answer
│
├── 02. Concept Questions
│   ├── Core Python
│   ├── Data Types
│   ├── Strings & Collections
│   ├── Functions
│   ├── OOP
│   ├── Exception Handling
│   ├── Iterators & Generators
│   ├── Decorators
│   ├── Memory & Internals
│   ├── Concurrency & Async
│   ├── Standard Library & Modern Python
│   ├── Testing & Engineering
│   └── Databases & APIs
│
├── 03. Code Questions
│   ├── Output-Based Questions
│   ├── Tricky Python Behaviour
│   ├── Find the Bug
│   └── Common Interview Traps
│
├── 04. Scenarios
│   ├── Real-World Python Scenarios
│   ├── Coding Interview Method
│   └── Project Questions
│
└── 05. Final Preparation
    ├── One-Week Plan
    └── Final Self-Test
```

---

# 🧭 01. How Python Interviews Work

**An interview tests how you think and communicate, not only what you know.**

| Part | What is tested |
|---|---|
| Concept questions | Understanding and clear explanations |
| Output puzzles | Precise mental model of Python |
| Coding task | Problem solving, clean code, complexity |
| Scenario or design | Experience, trade-offs, practical judgement |
| Project discussion | What *you* really did and learned |

### A good answer has four parts

```text
1. Definition   → one clear sentence
2. Reason       → why it exists or why it matters
3. Example      → small and concrete
4. Limitation   → when you would not use it
```

### Example: "What is a generator?"

> A generator is an iterator written as a function with `yield`. It produces values one at a time, so memory use stays small. I used one to process a log file of several gigabytes line by line. It can be consumed only once, so if I need the data repeatedly, I use a list.

### When you do not know the answer

Say so, and then say what you *do* know and how you would find out. Guessing with confidence is the worst option.

---

# 🐍 02. Core Python Questions

### 1. What kind of language is Python?

High-level, dynamically and strongly typed, multi-paradigm, with automatic memory management. *Dynamically typed*: types belong to objects, and they are checked at runtime. *Strongly typed*: `"5" + 3` raises an error instead of converting silently.

### 2. Is Python compiled or interpreted?

Both. CPython compiles source code to bytecode, and a virtual machine interprets the bytecode.

### 3. What is the difference between `is` and `==`?

`is` compares identity (the same object); `==` compares values. Use `is` for `None`.

### 4. What does `if __name__ == "__main__"` do?

`__name__` is `"__main__"` only when the file is run directly. The guard prevents code from running during an import.

### 5. What are truthy and falsy values?

Every object has a truth value. Falsy: `False`, `None`, zero of every numeric type, and empty containers and strings. Everything else is truthy by default.

### 6. What do `and` and `or` return?

One of the operands, not necessarily a boolean. `or` returns the first truthy value, `and` returns the first falsy value, and otherwise both return the last operand.

```python
print(0 or "default")
print("a" and "b")
print([] and 1 / 0)
```

Output:

```text
default
b
[]
```

The last line raises no error, because `and` stops at the first falsy value.

### 7. What is the difference between a module, a package, and a library?

A module is one file, a package is a directory of modules, and a library is a general word for reusable code, usually one or more packages.

### 8. What is the difference between `break`, `continue`, and `pass`?

`break` ends the loop, `continue` starts the next iteration, and `pass` does nothing.

### 9. What does the `else` of a loop do?

It runs when the loop ended **without** `break`. It is useful for searches.

```python
for number in [4, 6, 8]:
    if number % 2:
        print("odd number found")
        break
else:
    print("all even")
```

Output:

```text
all even
```

### 10. What is PEP 8?

The official style guide. Consistent style makes code easier to read, and tools such as Ruff enforce it.

---

# 🔢 03. Data Type Questions

### 1. Which built-in types are mutable?

`list`, `dict`, `set`, and `bytearray`. Immutable: `int`, `float`, `bool`, `str`, `bytes`, `tuple`, `frozenset`, and `None`.

### 2. Why is `0.1 + 0.2 != 0.3`?

Floats are stored in binary with limited precision, and 0.1 has no exact binary form. Compare with `math.isclose()`, and use `Decimal` for money.

### 3. Can an integer overflow in Python?

No. `int` has arbitrary precision and is limited only by memory. NumPy integers have a fixed size and can overflow.

### 4. What is the difference between `/`, `//`, and `%`?

`/` returns a float, `//` rounds down to negative infinity, and `%` returns the remainder with the sign of the divisor.

```python
print(7 / 2, 7 // 2, 7 % 2)
print(-7 // 2, -7 % 2)
```

Output:

```text
3.5 3 1
-4 1
```

### 5. Is `bool` an integer?

Yes, `bool` is a subclass of `int`: `True == 1` and `sum([True, True])` is `2`.

### 6. What is `None`?

The single object that represents "no value". It is not the same as `0`, `False`, or an empty string.

### 7. What is the difference between `str` and `bytes`?

`str` contains Unicode characters, `bytes` contains raw numbers from 0 to 255. `encode()` converts text to bytes, `decode()` converts back, and both need an encoding such as UTF-8.

```python
text = "é"
data = text.encode("utf-8")
print(data, len(text), len(data), data.decode("utf-8") == text)
```

Output:

```text
b'\xc3\xa9' 1 2 True
```

### 8. What does hashable mean?

The object has a hash that never changes during its lifetime and can be compared for equality. Only hashable objects can be dictionary keys or set members.

---

# 🧺 04. String & Collection Questions

### 1. List vs tuple?

A list is mutable and normally holds many items of the same kind. A tuple is immutable and normally represents one record. Tuples can be dictionary keys if their contents are hashable.

### 2. List vs set for membership tests?

`in` is O(n) for a list and O(1) on average for a set, because a set uses hashing.

### 3. How does a dictionary work?

It is a hash table: the hash of the key decides where the entry is stored. Average lookup is O(1). Since Python 3.7 dictionaries keep insertion order.

### 4. What happens with a hash collision?

The dictionary searches another place and uses `==` to find the correct key. This is why `__hash__` and `__eq__` must agree.

### 5. `append()` vs `extend()`?

`append(x)` adds one object; `extend(iterable)` adds every item.

### 6. `remove()` vs `pop()` vs `del`?

`remove(value)` deletes the first equal value, `pop(index)` deletes and returns an item, `del items[index]` deletes without returning.

### 7. `sort()` vs `sorted()`?

`list.sort()` changes the list and returns `None`. `sorted()` accepts any iterable and returns a new list. Both are stable and take O(n log n).

### 8. How do you remove duplicates and keep the order?

```python
items = ["b", "a", "b", "c", "a"]

print(list(dict.fromkeys(items)))
```

Output:

```text
['b', 'a', 'c']
```

### 9. Why are strings immutable, and why does it matter?

They can be shared, cached, and used as dictionary keys. Building a long string with `+=` in a loop may copy it again and again, so use `"".join(parts)`.

### 10. How do you reverse a string? Check for a palindrome?

```python
text = "Level"
print(text[::-1])
print(text.lower() == text.lower()[::-1])
```

Output:

```text
leveL
True
```

### 11. How do you count items?

`collections.Counter(items).most_common(n)`.

### 12. What is the complexity of common list operations?

| Operation | Complexity |
|---|---|
| `items[i]`, `len(items)` | O(1) |
| `append()`, `pop()` | O(1) amortized |
| `insert(0, x)`, `pop(0)` | O(n) |
| `x in items`, `remove(x)` | O(n) |
| `sort()` | O(n log n) |

For both ends use `collections.deque`.

---

# ⚙️ 05. Function Questions

### 1. What are `*args` and `**kwargs`?

`*args` collects extra positional arguments in a tuple, and `**kwargs` collects extra keyword arguments in a dictionary. In a call, the same symbols unpack.

### 2. How are arguments passed?

The reference to the object is passed. Mutating the object is visible to the caller; rebinding the parameter is not.

### 3. What is wrong with a mutable default argument?

The default is created once, when the function is defined, and is shared by all calls. Use `None` and create the object inside.

### 4. What is LEGB?

The search order for names: Local, Enclosing, Global, Built-in.

### 5. What is a closure?

A function that remembers variables from its enclosing scope.

### 6. `global` vs `nonlocal`?

`global` assigns to a module-level name; `nonlocal` assigns to a name of the enclosing function.

### 7. What is a lambda?

An anonymous function that consists of one expression, typically used as a `key=` argument.

### 8. What is recursion, and what is its limit?

A function that calls itself with a smaller problem until a base case. CPython limits the depth to 1000 by default and does not optimize tail calls.

### 9. What do `/` and `*` mean in a signature?

Before `/`: positional-only. After `*`: keyword-only.

### 10. Pure function?

Same input, same output, no side effects.

---

# 🏛️ 06. OOP Questions

### 1. What are the four pillars of OOP?

| Pillar | Meaning |
|---|---|
| Encapsulation | Data and behaviour together, with a controlled interface |
| Abstraction | Show the purpose, hide the details |
| Inheritance | A class extends another one (*is a*) |
| Polymorphism | Different objects, same interface |

### 2. `__new__` vs `__init__`?

`__new__` creates the instance, and `__init__` initializes it.

### 3. Instance, class, and static methods?

| Method | First argument | Use |
|---|---|---|
| Instance | `self` | Works with the object |
| `@classmethod` | `cls` | Alternative constructors |
| `@staticmethod` | None | Related helper function |

### 4. What is the difference between class and instance attributes?

A class attribute is shared by all instances. Assigning through `self` creates an instance attribute that hides it.

```python
class Dog:
    tricks = []                 # shared

    def __init__(self, name):
        self.name = name        # separate


a, b = Dog("A"), Dog("B")
a.tricks.append("sit")
print(b.tricks)
```

Output:

```text
['sit']
```

### 5. What is the MRO?

The method resolution order: the order in which classes are searched, calculated with the C3 algorithm. `super()` continues with the **next** class in that order.

### 6. Does Python have private attributes?

Not really. `_name` is a convention, and `__name` is name-mangled to `_Class__name` to avoid accidental conflicts in subclasses.

### 7. Composition vs inheritance?

Inheritance is *is a*, composition is *has a*. Prefer composition when you only want to reuse behaviour, because it couples the classes less.

### 8. What is duck typing?

An object is suitable if it has the required behaviour, whatever its class is. `typing.Protocol` describes this for type checkers.

### 9. `__str__` vs `__repr__`?

`__str__` is for users, `__repr__` for developers. If only one is written, write `__repr__`.

### 10. What happens if you define `__eq__` without `__hash__`?

`__hash__` becomes `None`, so instances cannot be used in sets or as dictionary keys.

### 11. What is an abstract base class?

A class that cannot be instantiated until all abstract methods are implemented.

### 12. What is a metaclass?

The class of a class. It controls how classes are created. `type` is the default. Most problems need only a class decorator or `__init_subclass__`.

---

# 🚨 07. Exception Handling Questions

### 1. Explain `try`, `except`, `else`, and `finally`.

`try` contains the risky code, `except` handles errors, `else` runs if there was no error, and `finally` always runs.

### 2. Why is a bare `except:` bad?

It also catches `KeyboardInterrupt` and `SystemExit` and hides programming errors. Catch specific exceptions.

### 3. EAFP vs LBYL?

"Easier to ask forgiveness than permission": try and handle the exception. "Look before you leap": check first. EAFP avoids race conditions, for example when opening a file.

### 4. What does `raise ... from ...` do?

It keeps the original exception as the cause, which makes the traceback more useful.

### 5. When do you create your own exception?

When the caller should be able to distinguish and handle a problem of *your* domain.

### 6. What is the order of `except` blocks?

From specific to general, because the first matching block wins.

### 7. What happens with `return` in `finally`?

It overrides other return values and silently discards an active exception. Avoid it.

---

# 🔁 08. Iterator & Generator Questions

### 1. Iterable vs iterator?

An iterable can create an iterator with `__iter__`. An iterator has `__next__`, remembers its position, and can be used once.

### 2. `yield` vs `return`?

`return` ends the function; `yield` hands out a value and pauses with the local state preserved.

### 3. Why use a generator?

Constant memory, immediate first results, and support for endless data.

### 4. List comprehension vs generator expression?

`[...]` builds the complete list, `(...)` produces values on demand.

### 5. What does `yield from` do?

It passes all values of another iterable through the generator.

### 6. How would you process a 50 GB file?

Iterate line by line or in chunks, transform with generators, and aggregate without storing everything.

### 7. What is `StopIteration`?

The signal from an iterator that no values are left. A `for` loop handles it automatically.

---

# 🎁 09. Decorator Questions

### 1. What is a decorator?

A callable that takes a function and returns a replacement with added behaviour. `@d` above `f` means `f = d(f)`.

### 2. Write one that logs calls.

```python
from functools import wraps


def log_calls(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("calling", function.__name__)
        return function(*args, **kwargs)

    return wrapper


@log_calls
def add(a, b):
    return a + b


print(add(2, 3))
```

Output:

```text
calling add
5
```

### 3. Why `functools.wraps`?

It keeps the name, docstring, and metadata of the original function.

### 4. How do you pass arguments to a decorator?

Add an outer function that receives the arguments and returns the decorator.

### 5. In which order do several decorators run?

They are applied from bottom to top; at call time the top wrapper runs first.

### 6. Give examples from real projects.

Caching, retry, timing, access control, route registration, and transactions.

---

# 🧠 10. Memory & Internals Questions

### 1. How does Python manage memory?

CPython counts references and frees an object when the count reaches zero. A garbage collector additionally frees unreachable cycles.

### 2. Shallow vs deep copy?

A shallow copy creates a new container with the same inner objects; a deep copy also duplicates the inner objects.

### 3. What does `del` do?

It removes a name or an item. The object disappears only when no references remain.

### 4. What is interning?

Reusing one object for equal immutable values. CPython does this for the integers from −5 to 256 and for many strings.

### 5. What is the GIL?

A lock in CPython that allows only one thread at a time to execute Python bytecode.

### 6. Can Python programs leak memory?

Yes, when objects stay referenced by accident: growing global containers, unlimited caches, or handlers that are never removed.

### 7. What is `__slots__`?

A fixed list of attributes that replaces the instance dictionary and saves memory.

### 8. What is in `__pycache__`?

Compiled bytecode of imported modules, which makes the next start faster.

---

# ⚡ 11. Concurrency & Async Questions

### 1. Concurrency vs parallelism?

Concurrency: several tasks make progress in overlapping time. Parallelism: they run at the same instant.

### 2. Threads, processes, or `asyncio`?

| Work | Choice |
|---|---|
| Very many network operations | `asyncio` |
| Some blocking I/O | Threads |
| Heavy Python calculation | Processes |

### 3. Why are threads useful in spite of the GIL?

The GIL is released while a thread waits for I/O.

### 4. What is a race condition?

The result depends on timing. Protect shared data with a lock, or avoid sharing.

### 5. What is a deadlock?

Threads wait for each other forever. Acquire locks in a fixed order.

### 6. What does `await` do?

It pauses the coroutine until the result is ready and lets the event loop run other tasks.

### 7. What is wrong with `time.sleep()` in a coroutine?

It blocks the whole event loop. Use `await asyncio.sleep()`, or `asyncio.to_thread()` for other blocking calls.

### 8. `gather()` vs `TaskGroup`?

`TaskGroup` cancels the remaining tasks when one fails and waits for all of them.

---

# 🧰 12. Standard Library & Modern Python Questions

| Question | Short answer |
|---|---|
| `defaultdict` vs `dict.get()`? | `defaultdict` creates and stores the default; `get()` only returns it |
| When `deque`? | Adding and removing at both ends |
| What does `lru_cache` need? | Hashable arguments and a deterministic function |
| `random` or `secrets`? | `secrets` for everything related to security |
| Why `pathlib`? | Readable, object-oriented, and portable paths |
| `json.dump` vs `json.dumps`? | To a file, or to a string |
| Naive vs aware datetime? | Without or with time zone; store UTC |
| Are type hints enforced? | No, only tools and some libraries use them |
| Dataclass vs named tuple? | Normal class, or immutable tuple with names |
| Why `Enum`? | Limited, named options instead of free text |
| `match` vs `switch`? | Matches structure and extracts values |
| What does `:=` do? | Assigns inside an expression |

---

# 🧪 13. Testing & Engineering Questions

### 1. Unit vs integration test?

One isolated piece, or several real parts together.

### 2. What is a fixture? A mock?

A fixture prepares what a test needs. A mock replaces a dependency and records how it was used.

### 3. How do you test code that calls an API?

Put the call behind a small function or class, replace it with a fake in unit tests, and test error cases such as timeouts. Add a few integration tests for the real client.

### 4. Does 100 % coverage prove correctness?

No. It proves only that the lines were executed.

### 5. How do you store secrets?

In environment variables or a secret manager; never in Git. A leaked secret is revoked first.

### 6. What is dependency injection?

Objects receive their dependencies from outside, which makes them testable and replaceable.

### 7. What do formatter, linter, and type checker do?

Layout, suspicious patterns, and inconsistent types.

### 8. How do you make code faster?

Measure first with a profiler. Then improve the algorithm or data structure, avoid repeated work, use vectorization or caching, and only at the end consider concurrency or compiled code.

---

# 🗄️ 14. Database & API Questions

### 1. How do you prevent SQL injection?

With parameterized queries; never build SQL with string formatting.

### 2. What is a transaction?

Several changes that are saved together or not at all.

### 3. What is an index?

A structure that makes searching faster and writing slightly slower.

### 4. `PUT` vs `PATCH` vs `POST`?

Replace, change part, create. `PUT` is idempotent, `POST` is not.

### 5. 401 vs 403 vs 404?

Not authenticated, not allowed, not found.

### 6. Which requests do you retry?

Temporary failures of idempotent operations, with backoff and a limit.

### 7. What is the N+1 problem?

One query for a list and one more for each item. Solve it with a join or a batch query.

---

# 🖨️ 15. Output-Based Questions

Cover the answer, predict the output, and explain **why** before you look.

### 1. Mutable default

```python
def f(x, items=[]):
    items.append(x)
    return items


print(f(1))
print(f(2, []))
print(f(3))
```

Output:

```text
[1]
[2]
[1, 3]
```

The default list is shared by the first and third call.

### 2. Late binding

```python
functions = [lambda: i for i in range(3)]
print([f() for f in functions])
```

Output:

```text
[2, 2, 2]
```

All lambdas look up the same variable after the loop has ended.

### 3. Shared rows

```python
grid = [[0] * 2] * 2
grid[0][0] = 5
print(grid)
```

Output:

```text
[[5, 0], [5, 0]]
```

Both rows are the same object.

### 4. Rebinding vs mutation

```python
a = [1, 2]
b = a
a += [3]
a = a + [4]
print(a, b)
```

Output:

```text
[1, 2, 3, 4] [1, 2, 3]
```

`+=` changes the shared list; `a + [4]` creates a new one.

### 5. Class attribute

```python
class Counter:
    total = 0

    def add(self):
        self.total += 1


x, y = Counter(), Counter()
x.add()
print(x.total, y.total, Counter.total)
```

Output:

```text
1 0 0
```

`self.total += 1` reads the class attribute but writes an instance attribute.

### 6. `finally` and `return`

```python
def f():
    try:
        return "try"
    finally:
        print("finally")


print(f())
```

Output:

```text
finally
try
```

### 7. `try / else`

```python
def check(value):
    try:
        int(value)
    except ValueError:
        return "except"
    else:
        return "else"
    finally:
        print("cleanup", end=" ")


print(check("1"), check("x"))
```

Output:

```text
cleanup cleanup else except
```

Both functions run before `print` shows their results.

### 8. Generator exhaustion

```python
numbers = (n for n in range(3))
print(sum(numbers), sum(numbers))
```

Output:

```text
3 0
```

### 9. Scope

```python
x = "global"


def outer():
    x = "outer"

    def inner():
        print(x)

    x = "changed"
    inner()


outer()
print(x)
```

Output:

```text
changed
global
```

The closure sees the current value of the variable, not the value at definition time.

### 10. Chained comparison

```python
print(1 < 3 < 2, (1 < 3) < 2)
print(False == False in [False])
```

Output:

```text
False True
True
```

`a < b < c` means `a < b and b < c`. The second line means `False == False and False in [False]`.

### 11. Tuple trap

```python
t = (1)
u = (1,)
print(type(t).__name__, type(u).__name__)
```

Output:

```text
int tuple
```

The comma creates the tuple, not the parentheses.

### 12. Dictionary keys

```python
d = {1: "int", 1.0: "float", True: "bool"}
print(d)
```

Output:

```text
{1: 'bool'}
```

`1 == 1.0 == True` and their hashes are equal. The first key stays; the last value wins.

### 13. Slices never fail

```python
items = [1, 2, 3]
print(items[5:], items[-2:], items[::-1], items[1:100])
```

Output:

```text
[] [2, 3] [3, 2, 1] [2, 3]
```

### 14. Copy of nested data

```python
original = {"a": [1]}
copy = original.copy()
copy["a"].append(2)
copy["b"] = 3
print(original)
```

Output:

```text
{'a': [1, 2]}
```

### 15. `super()` and the MRO

```python
class A:
    def run(self):
        return "A"


class B(A):
    def run(self):
        return "B" + super().run()


class C(A):
    def run(self):
        return "C" + super().run()


class D(B, C):
    pass


print(D().run())
```

Output:

```text
BCA
```

The MRO is D, B, C, A. In `B`, `super()` means `C`.

### 16. Decorator order

```python
def star(f):
    return lambda: "*" + f() + "*"


def dash(f):
    return lambda: "-" + f() + "-"


@star
@dash
def word():
    return "hi"


print(word())
```

Output:

```text
*-hi-*
```

### 17. Unpacking

```python
first, *middle, last = "python"
print(first, middle, last)
```

Output:

```text
p ['y', 't', 'h', 'o'] n
```

### 18. Definition-time execution

```python
def decorator(f):
    print("decorating", f.__name__)
    return f


@decorator
def task():
    print("running")


print("ready")
task()
```

Output:

```text
decorating task
ready
running
```

### 19. Conditional expression and precedence

```python
print("a" + "b" if False else "c")
print(not 1 == 2)
print(2 ** 3 ** 2, -3 ** 2)
```

Output:

```text
c
True
512 -9
```

### 20. Removing while iterating

```python
items = [1, 2, 2, 3]
for item in items:
    if item == 2:
        items.remove(item)
print(items)
```

Output:

```text
[1, 2, 3]
```

After removing the first `2`, the second one moves to the current position and is skipped.

---

# 🌀 16. Tricky Python Behaviour

### String multiplication and adjacent strings

```python
names = ["Alice" "Bob", "Carl"]        # a comma is missing
print(len(names), names[0])
```

Output:

```text
2 AliceBob
```

### `sort()` returns `None`

```python
numbers = [3, 1, 2]
result = numbers.sort()
print(result, numbers)
```

Output:

```text
None [1, 2, 3]
```

### `or` with a valid zero

```python
def set_timeout(seconds=None):
    return seconds or 30             # 0 is falsy!


def set_timeout_fixed(seconds=None):
    return 30 if seconds is None else seconds


print(set_timeout(0), set_timeout_fixed(0))
```

Output:

```text
30 0
```

### `in` with `or`

```python
color = "blue"

if color == "red" or "green":        # always true: "green" is truthy
    print("wrong test")
if color in ("red", "green"):
    print("never printed")
```

Output:

```text
wrong test
```

### NaN

```python
nan = float("nan")
print(nan == nan, nan in [nan], nan != nan)
```

Output:

```text
False True True
```

NaN is not equal to itself, but `in` checks identity first.

### `round()`

```python
print(round(0.5), round(1.5), round(2.5))
```

Output:

```text
0 2 2
```

Exact halves are rounded to the nearest even number.

### Loop variable after the loop

```python
for i in range(3):
    pass
print(i)

squares = [n * n for n in range(3)]
print("n" in globals())
```

Output:

```text
2
False
```

A `for` loop leaks its variable; a comprehension does not.

---

# 🐞 17. Find the Bug

### 1. Shared state

```python
class Cart:
    items = []                       # bug: shared by all carts

    def add(self, item):
        self.items.append(item)


class FixedCart:
    def __init__(self):
        self.items = []              # one list per object

    def add(self, item):
        self.items.append(item)


a, b = Cart(), Cart()
a.add("pen")
c, d = FixedCart(), FixedCart()
c.add("pen")
print(b.items, d.items)
```

Output:

```text
['pen'] []
```

### 2. Wrong exception range

```text
try:
    user = load_user(user_id)
    send_mail(user)                 # its KeyError is also caught
except KeyError:
    print("user not found")         # misleading message

Fix: keep only load_user() in try and move send_mail() to else.
```

### 3. Missing `await`

```text
async def save(data): ...

async def handler(data):
    save(data)          # nothing is saved
    return "ok"

Fix: await save(data)
```

### 4. Check, then use

```text
if os.path.exists(path):
    os.remove(path)     # another process may delete it in between

Fix: try os.remove(path) and handle FileNotFoundError.
```

### 5. Quadratic work

```python
def duplicates_slow(items):
    # count() scans the whole list for every item: O(n²)
    return sorted({item for item in items if items.count(item) > 1})


def duplicates_fast(items):
    # One pass with a set: O(n)
    seen, repeated = set(), set()
    for item in items:
        (repeated if item in seen else seen).add(item)
    return sorted(repeated)


data = [3, 1, 3, 2, 1]
print(duplicates_slow(data), duplicates_fast(data))
```

Output:

```text
[1, 3] [1, 3]
```

---

# 🪤 18. Common Interview Traps

| Trap | Correct view |
|---|---|
| "Python is pass by reference" | The reference is passed; rebinding is local |
| "Tuples are completely immutable" | They can contain mutable objects |
| "The GIL makes my code thread-safe" | `counter += 1` still needs a lock |
| "`del` frees memory" | It removes a name |
| "`__init__` is the constructor" | `__new__` creates, `__init__` initializes |
| "`async` makes code faster" | It helps only with waiting |
| "Private attributes are protected" | Name mangling is not security |
| "Sets are ordered like dictionaries" | Sets have no guaranteed order |
| "`is` worked for my numbers" | Integer caching is an implementation detail |
| "Type hints validate input" | They do nothing at runtime |
| "Lambda is faster than `def`" | Both create the same kind of function |
| "More threads mean more speed" | Not for CPU-bound Python code |

---

# 🌍 19. Real-World Python Scenarios

There is no single correct answer. Show a structured way of thinking: **clarify → measure → decide → verify**.

### 1. "Our API endpoint is slow. What do you do?"

```text
1. Clarify: since when, for whom, how slow, what changed?
2. Measure: logs, traces, or a profiler — where is the time spent?
3. Typical causes: N+1 queries, missing index, slow external API
   without a timeout, large responses, blocking code in async
4. Fix the largest cause, and measure again
5. Add an alert so that it is noticed earlier next time
```

### 2. "The service uses more and more memory."

Look for growing caches, global lists, unclosed connections, and handlers that are never removed. Compare two `tracemalloc` snapshots. Restarting is an emergency measure, not a solution.

### 3. "You must import 10 million rows every night."

Stream the source, validate rows, load in batches inside transactions, make the job idempotent, log counts, and quarantine bad rows. Ask whether an incremental load is possible.

### 4. "A customer reports a bug that you cannot reproduce."

Collect exact input, time, and version; search the logs with the request ID; compare environments; add focused logging; and write a failing test as soon as the cause is known.

### 5. "How would you design a rate limiter?"

```python
import time
from collections import deque


class RateLimiter:
    """Allow at most `limit` calls in `window` seconds."""

    def __init__(self, limit, window, clock=time.monotonic):
        self._limit = limit
        self._window = window
        self._clock = clock           # injected: testable without waiting
        self._calls = deque()

    def allow(self):
        now = self._clock()

        # Forget the calls that are older than the window.
        while self._calls and now - self._calls[0] >= self._window:
            self._calls.popleft()

        if len(self._calls) >= self._limit:
            return False

        self._calls.append(now)
        return True


times = iter([0, 1, 2, 10.5])
limiter = RateLimiter(limit=2, window=10, clock=lambda: next(times))
print([limiter.allow() for _ in range(4)])
```

Output:

```text
[True, True, False, True]
```

Then discuss: several servers need shared storage such as Redis, several threads need a lock, and rejected clients should receive 429 with `Retry-After`.

### 6. "You inherit a 2,000-line script without tests."

Do not rewrite it at once. Run it, record its present behaviour with characterization tests, extract pure functions step by step, and commit in small pieces.

### 7. "A third-party API fails for an hour. What happens to your system?"

Timeouts, limited retries with backoff, a fallback or cached data, a queue for work that can wait, a clear message for users, and an alert for the team.

---

# 💻 20. Coding Interview Method

```text
        Repeat the problem in your own words
                         ↓
    Ask about input size, types, and edge cases
                         ↓
           Work through one small example
                         ↓
   Describe a simple solution and its complexity
                         ↓
Improve it: hashing, two pointers, sorting, caching
                         ↓
     Write clean code and explain while typing
                         ↓
     Test with normal, empty, and extreme input
                         ↓
          State time and space complexity
```

### Useful sentences

```text
"May the input be empty or contain duplicates?"
"A direct solution is O(n²). With a dictionary I can do it in O(n)."
"Let me check it with an empty list."
"In production I would also validate the input and add tests."
```

### Example: two sum

```python
def two_sum(numbers, target):
    """Return the indexes of two numbers that add up to target."""
    seen = {}                             # value → index

    for index, number in enumerate(numbers):
        if target - number in seen:
            return seen[target - number], index
        seen[number] = index

    return None


print(two_sum([2, 7, 11, 15], 9), two_sum([3, 3], 6), two_sum([], 1))
```

Output:

```text
(0, 1) (0, 1) None
```

Time O(n), space O(n). Chapter 22 contains many more problems.

---

# 🗣️ 21. Project Questions

Prepare two projects in the **STAR** form:

```text
Situation → What was the context?
Task      → What was your responsibility?
Action    → What did YOU decide and build, and why?
Result    → What changed? Use numbers if you have them.
```

### Typical questions

```text
What was the hardest problem, and how did you solve it?
Why did you choose this database or framework?
What would you do differently today?
How did you test it?
How did you handle errors and configuration?
Tell me about a mistake you made.
```

### Questions that you can ask

```text
How does code get from a laptop to production?
How do you review and test code?
What would be my first task?
What is the biggest technical problem at the moment?
```

---

# 📅 22. One-Week Revision Plan

| Day | Topics | Practice |
|---|---|---|
| 1 | Chapters 01–04 | Output questions 1–10 |
| 2 | Chapter 05 and 12 | Write a class with validation and a dataclass |
| 3 | Chapters 06–08 | File and exception tasks |
| 4 | Chapters 09–11 | Write a generator and a decorator from memory |
| 5 | Chapters 13–14 | Context manager, thread pool, `asyncio` |
| 6 | Chapters 15–17 | SQL, API questions, scenarios |
| 7 | Chapter 22 | 5 coding problems, project stories, rest |

Use the revision files, not the detailed chapters. Speak your answers aloud: explaining is a different skill from understanding.

---

# 🧪 23. Final Self-Test — 35 Questions

> **Rule:** Answer aloud, in less than one minute each, with one example.

```text
1. Explain dynamic and strong typing.

2. Compare is and ==.

3. Why are default arguments dangerous?

4. Explain LEGB.

5. Explain how arguments are passed.

6. Compare list, tuple, set, and dictionary.

7. Explain how a dictionary finds a key.

8. What is hashable?

9. Compare shallow and deep copy.

10. What do *args and **kwargs do?

11. Explain a closure.

12. Write a decorator with an argument.

13. Compare iterator, iterable, and generator.

14. Why is a generator memory-efficient?

15. Explain the four pillars of OOP.

16. Explain the MRO with a diamond.

17. Compare class, static, and instance methods.

18. Composition or inheritance?

19. Why must __eq__ and __hash__ agree?

20. Explain try, except, else, finally.

21. Why avoid a bare except?

22. What is a context manager?

23. How does CPython free memory?

24. What is the GIL, and what does it not protect?

25. Threads, processes, or asyncio?

26. What is a race condition?

27. What does await do?

28. How do you prevent SQL injection?

29. What is a transaction?

30. Which HTTP errors should be retried?

31. What is a fixture? What is a mock?

32. How do you find a slow function?

33. How do you structure a new project?

34. How do you handle secrets?

35. Describe a difficult bug that you solved.
```

---

# ⚡ 24. Quick Revision

```text
IDENTITY
→ is

EQUALITY
→ ==

ASSIGNMENT
→ Never copies

DEFAULTS
→ Created once

CLOSURE
→ Remembers the variable

DICT / SET
→ Hash table, O(1) on average

GENERATOR
→ Lazy, one pass

DECORATOR
→ f = d(f)

MRO
→ Order of class lookup

GIL
→ One thread runs bytecode

I/O
→ asyncio or threads

CPU
→ Processes

SQL
→ Parameters, never strings

RETRY
→ Temporary and idempotent only

SCENARIO
→ Clarify, measure, decide, verify
```

---

# 🧠 25. Final Mental Model

```text
Question
   │
   ↓
Definition in one sentence
   │
   ↓
Why does it exist?
   │
   ↓
Small example
   │
   ↓
Limitation or trade-off
   │
   ↓
Stop talking and listen
```

---

# ✅ 26. Chapter Completion Checklist

```text
CONCEPTS
☐ Core Python
☐ Data types
☐ Collections
☐ Functions
☐ OOP
☐ Exceptions
☐ Iterators and generators
☐ Decorators
☐ Memory
☐ Concurrency
☐ Databases and APIs

CODE
☐ I predicted at least 16 of 20 outputs correctly.
☐ I can explain every trap.
☐ I can find the five bugs.

COMMUNICATION
☐ I answer in four parts.
☐ I ask clarifying questions.
☐ I prepared two project stories.

PRACTICE
☐ I ran 21_Revision_Interview.py.
☐ I can answer the 35 self-test questions aloud.
```

---

# 🚀 Next Chapter

```text
19. Python for AI & Machine Learning
        ↓
20. Professional Python Project Structure
        ↓
21. Python Interview Revision
        ↓
22. Python Coding & DSA Practice
```

> **Detailed learning:** `21_Interview_Revision.md`
>
> **Next revision:** `21_Revision_Interview.py`
>
> **Next chapter:** `22_Python_Coding_Practice.md`

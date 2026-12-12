# 🐍 Python Engineering — 11. Memory Management & Python Internals

> **Purpose:** Understand what actually happens behind names, assignments, copies, and function calls, so that surprising behaviour becomes predictable.
>
> This chapter moves from the object model to references, identity, mutability, copying, reference counting, garbage collection, interning, namespaces, and the path from source code to bytecode.
>
> **Important:** Python the *language* and CPython the *implementation* are different things. Where a behaviour belongs only to CPython, this chapter says so. Never build program logic on implementation details.

---

# 🗺️ Chapter Roadmap

```text
11. Memory Management & Python Internals
│
├── 01. Object Model
│   ├── Everything is an Object
│   ├── Identity, Type & Value
│   └── Names and References
│
├── 02. Identity & Mutability
│   ├── is vs ==
│   ├── Mutable vs Immutable
│   ├── Argument Passing
│   └── Mutable Default Arguments
│
├── 03. Copying
│   ├── Assignment
│   ├── Shallow Copy
│   └── Deep Copy
│
├── 04. Memory Management
│   ├── Reference Counting
│   ├── del
│   ├── Reference Cycles
│   ├── Garbage Collector
│   ├── Weak References
│   └── Memory Leaks
│
├── 05. Optimizations
│   ├── Interning
│   ├── Small Integer Cache
│   └── __slots__
│
├── 06. Namespaces
│   ├── globals() and locals()
│   ├── LEGB
│   └── Local Variable Rules
│
├── 07. Execution Internals
│   ├── Source to Bytecode
│   ├── dis
│   ├── Call Stack and Frames
│   └── .pyc Files
│
└── 08. Measuring
    ├── sys.getsizeof
    ├── tracemalloc
    └── timeit
```

---

# 🧱 01. Everything Is an Object

**In Python every value is an object: numbers, strings, functions, classes, modules, and even `None`.**
Every object has three properties: an **identity**, a **type**, and a **value**.
Identity and type never change during the object's lifetime. Only the value may change, and only if the type is mutable.

```python
number = 42


def greet():
    pass


for item in (number, "text", greet, int, None):
    print(type(item).__name__, isinstance(item, object))
```

Output:

```text
int True
str True
function True
type True
NoneType True
```

| Property | How to inspect it | Can it change? |
|---|---|---|
| Identity | `id(obj)` | No |
| Type | `type(obj)` | Effectively no |
| Value | The object itself | Only for mutable types |

In CPython `id()` is the object's memory address. An identity is unique only **while the object is alive**; it may be reused later.

---

# 🏷️ 02. Names, References, and Objects

**A variable in Python is a name that refers to an object; it is not a box that contains a value.**
Assignment never copies an object. It only makes a name refer to an object.
Several names can refer to the same object, so a change made through one name is visible through all of them.

```python
a = [1, 2]
b = a           # b refers to the SAME list

b.append(3)

print(a)
print(a is b)
```

Output:

```text
[1, 2, 3]
True
```

```text
a ──┐
    ├──→ [1, 2, 3]
b ──┘
```

### Rebinding vs mutating

```python
a = [1, 2]
b = a

b = b + [3]     # creates a new list and rebinds b

print(a)
print(b)
print(a is b)
```

Output:

```text
[1, 2]
[1, 2, 3]
False
```

```text
Mutating  → changes the object; every name sees it
Rebinding → changes one name; other names are unaffected
```

### ⚠️ `+=` depends on the type

```python
numbers = [1]
alias = numbers
numbers += [2]          # list: changed in place
print(alias)

text = "a"
alias = text
text += "b"             # str: a new object is created
print(alias)
```

Output:

```text
[1, 2]
a
```

---

# 🔍 03. Identity vs Equality

**`is` asks whether two names refer to the same object; `==` asks whether two objects have equal values.**
`==` calls the `__eq__()` method, so a class decides what equality means. `is` cannot be customized.

```python
first = [1, 2]
second = [1, 2]

print(first == second)
print(first is second)
```

Output:

```text
True
False
```

### When to use `is`

```text
✅ x is None
✅ x is True / x is False   (rare; usually just "if x")
✅ x is SENTINEL            (a unique marker object)
❌ x is 5
❌ name is "Alice"
```

### Sentinel objects

```python
_MISSING = object()


def get_setting(settings, key, default=_MISSING):
    if key in settings:
        return settings[key]

    # None is a valid default, so a unique object marks "not provided".
    if default is _MISSING:
        raise KeyError(key)

    return default


print(get_setting({}, "theme", default=None))
```

Output:

```text
None
```

---

# 🧊 04. Mutable vs Immutable Objects

**A mutable object can change its value in place; an immutable object cannot.**
Immutability makes objects safe to share and allows them to be hashable, which dictionary keys and set members require.

| Immutable | Mutable |
|---|---|
| `int`, `float`, `complex`, `bool` | `list` |
| `str`, `bytes` | `dict` |
| `tuple`, `frozenset` | `set`, `bytearray` |
| `None` | Most custom class instances |

```python
text = "cat"

try:
    text[0] = "b"
except TypeError as error:
    print(error)

# String methods always return a new object.
print(text.replace("c", "b"), text)
```

Output:

```text
'str' object does not support item assignment
bat cat
```

### A famous puzzle

```python
data = ([1], 2)

try:
    data[0] += [9]
except TypeError as error:
    print("TypeError:", error)

print(data)
```

Output:

```text
TypeError: 'tuple' object does not support item assignment
([1, 9], 2)
```

`+=` first changed the list in place (success) and then tried to assign the result back into the tuple (failure). Both effects are visible. Use `data[0].append(9)` instead.

---

# 📬 05. How Arguments Are Passed

**Python passes a reference to the same object, a model often called "call by sharing" or "pass by object reference".**
It is neither classic call by value nor call by reference.
The function can **mutate** the caller's object, but **rebinding** the parameter does not affect the caller.

```python
def mutate(items):
    items.append("new")


def rebind(items):
    items = ["replaced"]


values = ["old"]

rebind(values)
print(values)

mutate(values)
print(values)
```

Output:

```text
['old']
['old', 'new']
```

```text
        Caller's name → object
                  ↓
 Function parameter → the same object
                  ↓
Mutation is shared, rebinding is local
```

---

# ⚠️ 06. Mutable Default Arguments, Explained

**Default values are evaluated once, when `def` runs, and are stored on the function object.**
Every call that omits the argument receives that same stored object.
Chapter 04 showed the bug; the internals show *why* it happens.

```python
def add(item, items=[]):
    items.append(item)
    return items


print(add.__defaults__)
add("a")
add("b")
print(add.__defaults__)
```

Output:

```text
([],)
(['a', 'b'],)
```

The list lives inside `add.__defaults__`. The correct version creates a new list per call:

```python
def add(item, items=None):
    if items is None:
        items = []

    items.append(item)
    return items


print(add("a"), add("b"))
```

Output:

```text
['a'] ['b']
```

---

# 📋 07. Shallow Copy

**A shallow copy creates a new outer container but keeps references to the same inner objects.**
Changes to the outer container are independent, but changes to shared inner objects appear in both copies.

```python
original = [[1, 2], [3, 4]]
copied = original.copy()

copied.append([5, 6])      # outer list: independent
copied[0].append(99)       # inner list: shared

print(original)
print(copied)
print(original[0] is copied[0])
```

Output:

```text
[[1, 2, 99], [3, 4]]
[[1, 2, 99], [3, 4], [5, 6]]
True
```

```text
original ──→ [ ●, ● ]
               │  │
               ↓  ↓
            [1,2] [3,4]
               ↑  ↑
               │  │
copied ────→ [ ●, ● , ● ]
```

### Ways to make a shallow copy

```text
items.copy()      items[:]          list(items)
data.copy()       dict(data)        {**data}
copy.copy(obj)
```

---

# 🧬 08. Deep Copy

**A deep copy recursively copies an object and everything it contains, producing a fully independent structure.**
`copy.deepcopy()` also handles circular references by remembering what it has already copied.

```python
import copy

original = {"name": "Alice", "scores": [80, 90]}
deep = copy.deepcopy(original)

deep["scores"].append(100)

print(original)
print(deep)
```

Output:

```text
{'name': 'Alice', 'scores': [80, 90]}
{'name': 'Alice', 'scores': [80, 90, 100]}
```

| Operation | New outer object? | New inner objects? | Cost |
|---|---|---|---|
| `b = a` | No | No | Almost free |
| `copy.copy(a)` | Yes | No | Proportional to the outer size |
| `copy.deepcopy(a)` | Yes | Yes | Proportional to everything inside |

### Best Practice

Deep copying is often a sign that data should have been immutable, or that a function should build a new result instead of modifying its input. Also note that some objects, such as open files and locks, cannot be deep copied.

---

# 🔢 09. Reference Counting

**CPython stores with every object a count of how many references point to it, and frees the object immediately when the count reaches zero.**
This is the main memory-management mechanism of CPython.
The count increases with a new name, a container entry, or an argument, and decreases when those disappear.

```python
import sys

data = []
print(sys.getrefcount(data))

alias = data
box = [data]
print(sys.getrefcount(data))

del alias
box.clear()
print(sys.getrefcount(data))
```

Output:

```text
2
4
2
```

`getrefcount()` shows **one more** than expected because passing the object as an argument creates a temporary reference. These numbers are CPython details and can differ between versions; since Python 3.12 some objects, such as `None` and small integers, are *immortal* and show a huge constant.

### Seeing an object being freed

```python
class Resource:
    def __del__(self):
        print("freed")


resource = Resource()
other = resource

del resource
print("one reference left")

other = None
print("done")
```

Output:

```text
one reference left
freed
done
```

---

# 🗑️ 10. What `del` Really Does

**`del name` removes the name, not the object.**
The object is freed only when no references remain.

```python
first = [1, 2]
second = first

del first

print(second)

try:
    first
except NameError as error:
    print(error)
```

Output:

```text
[1, 2]
name 'first' is not defined
```

```text
del name        → remove a name
del items[0]    → remove a list item
del data["k"]   → remove a dictionary key
del obj.attr    → remove an attribute
```

### ⚠️ Do not rely on `__del__()`

`__del__()` runs at an unpredictable time and may not run at all when the interpreter exits. Use `with` (chapter 13) to release files, locks, and connections.

---

# 🔄 11. Reference Cycles

**A reference cycle occurs when objects refer to each other, so their counts never reach zero even when nothing else uses them.**
Reference counting alone cannot free them.

```python
import gc
import weakref


class Node:
    def __init__(self):
        self.partner = None


gc.disable()        # Make the demonstration predictable.

a = Node()
b = Node()
a.partner = b
b.partner = a

probe = weakref.ref(a)   # Observe the object without keeping it alive.

del a, b
print("alive after del:", probe() is not None)

gc.collect()
print("alive after gc :", probe() is not None)

gc.enable()
```

Output:

```text
alive after del: True
alive after gc : False
```

---

# ♻️ 12. The Garbage Collector

**CPython's `gc` module runs an additional collector whose only job is to find and free unreachable reference cycles.**
It is *generational*: new objects are checked often and long-lived objects rarely, because most objects die young.
It runs automatically, and you almost never need to call it.

```text
                  Object created
                        ↓
  Reference count reaches 0? → freed immediately
                        ↓
Part of a cycle? → waits for the garbage collector
                        ↓
         Cycle unreachable → gc frees it
```

| Mechanism | Frees | When |
|---|---|---|
| Reference counting | Objects with no references | Immediately |
| Garbage collector | Unreachable cycles | Periodically |

### When would you call `gc.collect()`?

```text
Tests that check for leaks
After deleting a very large cyclic structure
Debugging memory problems
```

In normal application code: do not.

---

# 🪶 13. Weak References

**A weak reference points to an object without keeping it alive.**
It is useful for caches and for child-to-parent links, where you want access without ownership.
When the object is gone, calling the weak reference returns `None`.

```python
import weakref


class Image:
    def __init__(self, name):
        self.name = name


cache = weakref.WeakValueDictionary()

image = Image("logo.png")
cache["logo"] = image

print("logo" in cache)

del image                 # the last strong reference

print("logo" in cache)
```

Output:

```text
True
False
```

Note: `int`, `str`, `tuple`, plain `list`, and plain `dict` objects do not support weak references.

---

# 💧 14. Memory Leaks in Python

**A Python memory leak is usually not lost memory but objects that are still referenced by something you forgot.**
Memory grows because a long-lived container or cache keeps growing.

### Typical causes

```text
A global list or dict that only grows
@lru_cache(maxsize=None) with endless different arguments
@lru_cache on methods (self is kept alive by the cache)
Event handlers that are never unregistered
Closures that capture large objects
Stored exception objects (their tracebacks keep frames alive)
```

### Fixes

```text
Limit caches (maxsize, expiry time)
Use weak references for observers and caches
Process data with generators
Release references you no longer need
Measure with tracemalloc before guessing
```

---

# 🪙 15. Object Interning and Caching

**Interning means reusing one object for equal immutable values in order to save memory and speed up comparison.**
CPython keeps the integers from **−5 to 256** permanently and interns many strings that look like identifiers.
This is why `is` sometimes *appears* to work for numbers and strings.

```python
# int("...") creates the values at runtime, so the compiler cannot merge them.
a, b = int("256"), int("256")
c, d = int("257"), int("257")

print(a is b)
print(c is d)
print(c == d)
```

Output:

```text
True
False
True
```

### Interning strings explicitly

```python
import sys

first = "".join(["user", " ", "name"])
second = "".join(["user", " ", "name"])

print(first is second)
print(sys.intern(first) is sys.intern(second))
```

Output:

```text
False
True
```

### ⚠️ Engineering Rule

These results depend on the Python version, and the same code may behave differently in the interactive shell and in a file. Recent versions print a `SyntaxWarning` for `x is 5`. **Compare values with `==`.**

---

# 🎰 16. `__slots__` and Instance Memory

**By default every instance stores its attributes in a dictionary; `__slots__` replaces that dictionary with fixed storage.**
This reduces memory when a program creates very many small objects, and it prevents accidental new attributes.

```python
class Normal:
    def __init__(self, x, y):
        self.x = x
        self.y = y


class Slotted:
    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x = x
        self.y = y


print(hasattr(Normal(1, 2), "__dict__"))
print(hasattr(Slotted(1, 2), "__dict__"))

try:
    Slotted(1, 2).z = 3
except AttributeError:
    print("cannot add z")
```

Output:

```text
True
False
cannot add z
```

Dataclasses support this directly: `@dataclass(slots=True)` (Python 3.10+).

---

# 🗂️ 17. Namespaces

**A namespace is a mapping from names to objects, and Python keeps separate namespaces for built-ins, modules, functions, and classes.**
Because they are separate, the same name can exist in different places without conflict.

```python
name = "global"


def show():
    name = "local"
    print(locals())
    print(globals()["name"])


show()
```

Output:

```text
{'name': 'local'}
global
```

| Namespace | Created | Destroyed |
|---|---|---|
| Built-in | Interpreter starts | Interpreter exits |
| Global (module) | Module is imported | Usually at interpreter exit |
| Local (function) | Function is called | Function returns (unless captured) |
| Class | `class` statement runs | With the class object |

---

# 🧭 18. LEGB and Compile-Time Scope

**Names are searched in the order Local, Enclosing, Global, Built-in, but *which* scope a name belongs to is decided when the function is compiled.**
If a name is assigned anywhere in a function, it is local in the **whole** function.

```python
value = 10


def broken():
    print(value)     # value is local here because of the next line
    value = 20


try:
    broken()
except UnboundLocalError as error:
    print(error)

print(broken.__code__.co_varnames)
```

Output:

```text
cannot access local variable 'value' where it is not associated with a value
('value',)
```

### Class bodies are special

```python
class Config:
    size = 3
    # A method does not see class names directly.

    def get(self):
        return self.size       # "return size" would be a NameError


print(Config().get())
```

Output:

```text
3
```

The class namespace is **not** part of the enclosing scopes of its methods. Use `self.size` or `Config.size`.

---

# ⚙️ 19. From Source Code to Execution

**CPython compiles source code to bytecode and then runs that bytecode in a virtual machine.**
So "Python is interpreted" is only half of the story: there is a compile step, but it happens automatically and produces bytecode rather than machine code.

```text
    Source code (.py)
            ↓
          Tokens
            ↓
Abstract Syntax Tree (AST)
            ↓
  Code object (bytecode)
            ↓
  Python Virtual Machine
            ↓
          Result
```

```python
import ast

tree = ast.parse("total = 2 + 3")
print(ast.dump(tree.body[0]))

code = compile("total = 2 + 3", "<example>", "exec")
namespace = {}
exec(code, namespace)
print(namespace["total"])
```

Output:

```text
Assign(targets=[Name(id='total', ctx=Store())], value=BinOp(left=Constant(value=2), op=Add(), right=Constant(value=3)))
5
```

⚠️ `exec()` and `eval()` run arbitrary code. Never use them on user input.

---

# 🔬 20. Reading Bytecode with `dis`

**The `dis` module shows the bytecode instructions of a function.**
You do not need it daily, but it settles arguments about what Python really does.

```python
import dis


def add(a, b):
    return a + b


dis.dis(add)
```

Example output (Python 3.12):

```text
  4           0 RESUME                   0

  5           2 LOAD_FAST                0 (a)
              4 LOAD_FAST                1 (b)
              6 BINARY_OP                0 (+)
             10 RETURN_VALUE
```

### What it shows

```text
LOAD_FAST      → read a local variable (array access, fast)
LOAD_GLOBAL    → read a global or built-in (dictionary lookup)
BINARY_OP      → apply an operator
RETURN_VALUE   → return the top of the stack
```

`a + b` is one instruction, but `counter += 1` is **several** (load, add, store). That is why it is not safe between threads, as chapter 14 explains. Instruction names change between Python versions.

---

# 🥞 21. Call Stack and Frames

**Each function call creates a frame that holds its local variables and its current position; frames are stacked until the calls return.**
A traceback is simply a printout of this stack at the moment of an exception.

```python
import inspect


def inner():
    # List the functions that are currently active.
    return [frame.function for frame in inspect.stack()]


def outer():
    return inner()


print(outer())
```

Output:

```text
['inner', 'outer', '<module>']
```

Recursion creates one frame per call, so Python limits the depth (1000 by default) and raises `RecursionError` instead of crashing.

---

# 📦 22. `.pyc` Files and `__pycache__`

**CPython saves the compiled bytecode of *imported* modules in `__pycache__` so that the next import can skip compilation.**
These files make **startup** faster; they do not make the program itself run faster.

```text
project/
├── tools.py
└── __pycache__/
    └── tools.cpython-312.pyc
```

```text
Python recompiles when the source file changes.
The file you run directly (the main script) is not cached.
Never edit .pyc files, and never commit __pycache__ to Git.
A .pyc file is not protection: bytecode can be decompiled.
```

---

# 🏎️ 23. Language vs Implementation

**"Python" is a language specification, and several programs implement it.**

| Implementation | Written in | Known for |
|---|---|---|
| CPython | C | The standard version you normally install |
| PyPy | RPython | Just-in-time compiler, fast for long-running pure Python |
| MicroPython | C | Microcontrollers |
| GraalPy | Java | Runs on GraalVM |

```python
import sys

print(sys.implementation.name)
```

Output:

```text
cpython
```

Reference counting, the small-integer cache, and the GIL are CPython details, not language rules. CPython also offers an optional *free-threaded* build without the GIL since version 3.13.

---

# 📏 24. Measuring Memory and Speed

**Measure before optimizing, because intuition about performance is often wrong.**

### `sys.getsizeof()` is shallow

```python
import sys

inner = list(range(1000))
outer = [inner]

# The outer list only stores one reference, so it looks tiny.
print(sys.getsizeof(outer) < sys.getsizeof(inner))
```

Output:

```text
True
```

### `tracemalloc` finds where memory was allocated

```python
import tracemalloc

tracemalloc.start()

data = [str(number) for number in range(50_000)]

current, peak = tracemalloc.get_traced_memory()
print(f"current {current / 1_000_000:.1f} MB, peak {peak / 1_000_000:.1f} MB")

top = tracemalloc.take_snapshot().statistics("lineno")[0]
print("allocated at line", top.traceback[0].lineno)

tracemalloc.stop()
```

Example output:

```text
current 3.1 MB, peak 3.1 MB
allocated at line 5
```

### `timeit` measures small pieces of code

```python
from timeit import timeit

setup = "items = list(range(10_000)); lookup = set(items)"

slow = timeit("9_999 in items", setup=setup, number=500)
fast = timeit("9_999 in lookup", setup=setup, number=500)

print("set lookup is faster:", fast < slow)
```

Output:

```text
set lookup is faster: True
```

For a whole program, use `python -m cProfile -s cumulative app.py`.

---

# 🧪 25. Complete Practical Example

A small cache that shows references, weak references, and memory limits working together.

```python
from collections import OrderedDict
import sys


class LimitedCache:
    """Keep at most max_items results; discard the least recently used."""

    __slots__ = ("_items", "_max_items", "hits", "misses")

    def __init__(self, max_items):
        self._items = OrderedDict()
        self._max_items = max_items
        self.hits = 0
        self.misses = 0

    def get(self, key, create):
        if key in self._items:
            self.hits += 1
            # Mark the key as recently used.
            self._items.move_to_end(key)
            return self._items[key]

        self.misses += 1
        value = create(key)
        self._items[key] = value

        # Drop the oldest entry. Removing the cache's reference lets
        # reference counting free the value if nobody else uses it.
        if len(self._items) > self._max_items:
            self._items.popitem(last=False)

        return value

    def keys(self):
        return list(self._items)


def load_report(name):
    return [name] * 1000


def main():
    cache = LimitedCache(max_items=2)

    january = cache.get("january", load_report)
    cache.get("february", load_report)
    same = cache.get("january", load_report)

    print("same object:", january is same)

    cache.get("march", load_report)      # february is discarded
    print("cached:", cache.keys())
    print("hits:", cache.hits, "misses:", cache.misses)

    # One name for january, one for same, one inside the cache,
    # plus the temporary argument reference.
    print("references:", sys.getrefcount(january))


if __name__ == "__main__":
    main()
```

Output:

```text
same object: True
cached: ['january', 'march']
hits: 1 misses: 3
references: 4
```

In real projects use `functools.lru_cache(maxsize=...)`, which already implements this strategy.

---

# ⚠️ 26. Common Mistakes

```text
❌ Believing that b = a makes a copy
❌ Using is to compare numbers or strings
❌ Using a shallow copy for nested data
❌ Using a mutable default argument
❌ Expecting del to free memory immediately in every case
❌ Cleaning up resources in __del__()
❌ Calling gc.collect() everywhere "to save memory"
❌ Trusting sys.getsizeof() for nested structures
❌ Using an unlimited cache in a long-running service
❌ Optimizing without measuring
```

### Shared rows

```python
wrong = [[0] * 2] * 2
wrong[0][0] = 1
print(wrong)

right = [[0] * 2 for _ in range(2)]
right[0][0] = 1
print(right)
```

Output:

```text
[[1, 0], [1, 0]]
[[1, 0], [0, 0]]
```

---

# 🌍 27. Real-Life Project Applications

```text
Backend services
→ Find caches and sessions that grow forever

Data engineering
→ Stream data instead of loading everything

AI / ML
→ Know when arrays share memory and when they are copied

Libraries
→ Use slots or weak references for many small objects

Debugging
→ Explain "impossible" changes caused by shared references

Interviews
→ Predict output of reference and copy questions
```

---

# 🎤 28. Interview Perspective

### How does Python manage memory?

CPython uses reference counting, which frees objects immediately at zero references, plus a generational garbage collector that frees unreachable cycles.

### Is Python pass by value or pass by reference?

Neither exactly. The reference to the object is passed. Mutation is visible to the caller; rebinding is not.

### `is` vs `==`?

`is` compares identity, `==` compares value.

### Shallow vs deep copy?

A shallow copy shares inner objects; a deep copy duplicates them recursively.

### Why does `a = 256; b = 256; a is b` give `True`?

CPython caches the integers from −5 to 256. It is an optimization, not a guarantee.

### What does `del` do?

It removes a name or an item. The object is freed only when nothing refers to it.

### Is Python compiled or interpreted?

CPython compiles source to bytecode and interprets the bytecode in a virtual machine.

### Can Python have memory leaks?

Yes: usually objects that remain referenced by caches, globals, or callbacks, or leaks inside C extensions.

---

# 🧪 29. Final Self-Test — 35 Questions

> **Rule:** Close the notes and answer from memory.

```text
1. What three properties does every object have?

2. What does id() return in CPython?

3. What is a variable in Python?

4. Does assignment copy an object?

5. What is the difference between mutation and rebinding?

6. Why does += behave differently for lists and strings?

7. What is the difference between is and ==?

8. Why should None be compared with is?

9. What is a sentinel object?

10. Name four immutable and three mutable types.

11. Can a tuple's contents change? Explain.

12. How are arguments passed in Python?

13. Where are default arguments stored?

14. What does a shallow copy share?

15. When is deepcopy() needed?

16. What objects cannot be deep copied?

17. What is a reference count?

18. Why does getrefcount() show one more than expected?

19. What does del actually remove?

20. Why should you not rely on __del__()?

21. What is a reference cycle?

22. What does the garbage collector do that reference counting cannot?

23. What does "generational" mean?

24. What is a weak reference, and when is it useful?

25. Name three typical causes of memory leaks.

26. What is interning?

27. Which integers does CPython cache?

28. What does __slots__ change?

29. What is a namespace?

30. When is a name decided to be local?

31. Why can a method not see class attributes directly?

32. List the steps from source code to execution.

33. What is stored in __pycache__, and what does it speed up?

34. Why is sys.getsizeof() misleading for nested data?

35. Which tools would you use to find a memory problem or a slow function?
```

---

# 🏋️ 30. Practice Problems

Predict the output before running each one.

```python
# Problem 1
a = [1, 2, 3]
b = a
a = a + [4]
print(b)

# Problem 2
x = {"k": [1]}
y = x.copy()
y["k"].append(2)
y["z"] = 0
print(x)

# Problem 3
def f(n, items=[]):
    items.append(n)
    return len(items)

print(f(1), f(1), f(1, []))

# Problem 4
t = (1, [2])
u = (1, [2])
print(t == u, t is u, t[1] is u[1])

# Problem 5
def change(d):
    d["a"] = 1
    d = {}
    d["b"] = 2

data = {}
change(data)
print(data)
```

Output:

```text
[1, 2, 3]
{'k': [1, 2]}
1 2 1
True False False
{'a': 1}
```

### Explanations

```text
1. a + [4] builds a new list and rebinds a; b keeps the old list.
2. The copy is shallow: the inner list is shared, the new key is not.
3. Two calls share the stored default; the third passes its own list.
4. Equal values, different objects at both levels.
5. The first line mutates the caller's dict; the rebinding is local.
```

---

# ⚡ 31. Quick Revision

```text
OBJECT
→ Identity + type + value

NAME
→ A label that refers to an object

ASSIGNMENT
→ Binds a name, never copies

IS
→ Same object

==
→ Equal value

MUTATION
→ Every reference sees it

REBINDING
→ Only one name changes

SHALLOW COPY
→ New outside, shared inside

DEEP COPY
→ Everything new

REFCOUNT
→ Frees at zero

GC
→ Frees cycles

WEAKREF
→ Observe without owning

INTERNING
→ Reuse immutable objects

BYTECODE
→ What the virtual machine runs
```

---

# 🧠 32. Final Mental Model

```text
Names            References         Objects
─────            ──────────         ───────
a  ────────────────────────────→  ┌──────────────┐
b  ────────────────────────────→  │ identity     │
items[0] ──────────────────────→  │ type         │
                                  │ value        │
                                  │ refcount = 3 │
                                  └──────┬───────┘
                                         │
                          references removed
                                         ↓
                    count = 0 ──→ freed immediately
                    in a cycle ─→ freed by gc
```

---

# ✅ 33. Chapter Completion Checklist

```text
OBJECT MODEL
☐ Identity, type, value
☐ Names and references
☐ Mutation vs rebinding
☐ is vs ==

COPYING
☐ Assignment
☐ Shallow copy
☐ Deep copy
☐ Argument passing

MEMORY
☐ Reference counting
☐ del
☐ Cycles
☐ Garbage collector
☐ Weak references
☐ Memory leaks

INTERNALS
☐ Interning
☐ __slots__
☐ Namespaces
☐ LEGB
☐ Bytecode
☐ Frames
☐ __pycache__

MEASURING
☐ sys.getsizeof
☐ tracemalloc
☐ timeit
☐ cProfile

REVISION
☐ I solved the practice problems.
☐ I can answer the 35 self-test questions.
```

---

# 🚀 Next Chapter

```text
09. Functional Python
        ↓
10. Iterators, Generators & Decorators
        ↓
11. Memory Management & Python Internals
        ↓
12. Modern Python Features
```

> **Detailed learning:** `11_Memory_Python_Internals.md`
>
> **Next revision:** `11_Revision_Memory_Python_Internals.md`
>
> **Next chapter:** `12_Modern_Python.md`

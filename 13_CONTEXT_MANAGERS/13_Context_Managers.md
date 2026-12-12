# 🐍 Python Engineering — 13. Context Managers

> **Purpose:** Learn to acquire and release resources safely, so that cleanup always happens — even when an exception occurs.
>
> This chapter moves from resource management and the `with` statement to the context manager protocol, class-based and generator-based managers, the `contextlib` tools, and asynchronous context managers.
>
> **Important:** A context manager answers one question: *what must always happen at the end?* If you can name that action, you probably need `with`.

---

# 🗺️ Chapter Roadmap

```text
13. Context Managers
│
├── 01. Resource Management
│   ├── What is a Resource?
│   ├── Why Cleanup Fails
│   └── try / finally
│
├── 02. with Statement
│   ├── Basic Use
│   ├── Multiple Managers
│   └── Scope of Variables
│
├── 03. Protocol
│   ├── __enter__
│   ├── __exit__
│   ├── Exception Handling
│   └── Suppressing Exceptions
│
├── 04. Custom Context Managers
│   ├── Class-Based
│   ├── Generator-Based
│   └── Choosing Between Them
│
├── 05. contextlib
│   ├── contextmanager
│   ├── closing
│   ├── suppress
│   ├── redirect_stdout
│   ├── nullcontext
│   └── ExitStack
│
├── 06. Advanced
│   ├── Reusable and Reentrant Managers
│   ├── Managers as Decorators
│   └── Async Context Managers
│
└── 07. Engineering Practices
    ├── Practical Example
    └── Common Mistakes
```

---

# 🧰 01. What Is Resource Management?

**A resource is something limited that a program must acquire, use, and then give back.**
Files, network connections, database transactions, locks, and temporary folders are typical resources.
If a program forgets to release them, it may lock files, exhaust connections, or lose data that was never flushed to disk.

```text
    Acquire
       ↓
      Use
       ↓
Release (always)
```

| Resource | Acquire | Release |
|---|---|---|
| File | `open()` | `close()` |
| Lock | `acquire()` | `release()` |
| Database transaction | `BEGIN` | `COMMIT` or `ROLLBACK` |
| Network connection | `connect()` | `close()` |
| Temporary directory | create | delete |
| Changed setting | set the new value | restore the old value |

---

# 💥 02. Why Manual Cleanup Fails

**Cleanup written after the work is skipped whenever an exception or an early return happens before it.**

```python
events = []


def unsafe():
    events.append("open")
    10 / 0                      # an exception jumps out here
    events.append("close")      # never reached


try:
    unsafe()
except ZeroDivisionError:
    pass

print(events)
```

Output:

```text
['open']
```

The resource was opened and never closed.

---

# 🧹 03. The `try / finally` Solution

**`finally` runs no matter how the block ends, so it is the correct manual solution.**
It works, but it must be repeated everywhere the resource is used, and it is easy to get wrong.

```python
from pathlib import Path

Path("notes.txt").write_text("hello", encoding="utf-8")

file = open("notes.txt", encoding="utf-8")

try:
    print(file.read())
finally:
    file.close()

print(file.closed)
```

Output:

```text
hello
True
```

⚠️ `open()` belongs **before** `try`. If `open()` itself fails, there is nothing to close.

A context manager packages this pattern once, so that every user gets it for free.

---

# 🚪 04. The `with` Statement

**`with` runs setup code before a block and guarantees cleanup code after it.**
The object after `with` is the *context manager*. The name after `as` receives whatever its `__enter__()` method returns.

```python
from pathlib import Path

Path("notes.txt").write_text("line 1\nline 2\n", encoding="utf-8")

with open("notes.txt", encoding="utf-8") as file:
    print(file.readline().strip())
    print("closed inside:", file.closed)

print("closed after :", file.closed)
```

Output:

```text
line 1
closed inside: False
closed after : True
```

### What `with` guarantees

```text
Normal end of the block     → cleanup runs
Exception in the block      → cleanup runs, then the exception continues
return / break / continue   → cleanup runs first
```

### Variables remain visible

`with` does not create a new scope. `file` still exists afterwards, but using it raises `ValueError` because it is closed.

---

# 🔗 05. Multiple Context Managers

**One `with` statement can manage several resources; they are released in the reverse order.**

```python
from contextlib import contextmanager


@contextmanager
def resource(name):
    print("open", name)
    yield name
    print("close", name)


with resource("A") as a, resource("B") as b:
    print("using", a, b)
```

Output:

```text
open A
open B
using A B
close B
close A
```

Since Python 3.10 the managers may be wrapped in parentheses, which is the cleanest way to split a long line:

```python
from pathlib import Path

Path("source.txt").write_text("data", encoding="utf-8")

with (
    open("source.txt", encoding="utf-8") as source,
    open("target.txt", "w", encoding="utf-8") as target,
):
    target.write(source.read().upper())

print(Path("target.txt").read_text(encoding="utf-8"))
```

Output:

```text
DATA
```

---

# 🔬 06. The Context Manager Protocol

**A context manager is any object with the methods `__enter__()` and `__exit__()`.**
`__enter__()` performs the setup and returns the value for `as`. `__exit__()` performs the cleanup and receives information about an exception, if there was one.

```python
class Demo:

    def __enter__(self):
        print("enter")
        return "the value for as"

    def __exit__(self, exc_type, exc_value, traceback):
        print("exit", exc_type)


with Demo() as value:
    print(value)
```

Output:

```text
enter
the value for as
exit None
```

### What Python does behind `with`

```text
manager = Demo()
value = manager.__enter__()

try:
    block
except:
    if not manager.__exit__(type, exception, traceback):
        raise
else:
    manager.__exit__(None, None, None)
```

If `__enter__()` raises, the block does not run and `__exit__()` is **not** called.

---

# 🧾 07. The `__exit__()` Parameters

**`__exit__()` receives the exception type, the exception object, and the traceback, or three `None` values when the block succeeded.**
This lets the manager choose different cleanup for success and failure, such as commit or rollback.

```python
class Transaction:

    def __enter__(self):
        print("BEGIN")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is None:
            print("COMMIT")
        else:
            print("ROLLBACK because of", exc_type.__name__)

        # Returning None (falsy) lets the exception continue.


with Transaction():
    print("insert row")

try:
    with Transaction():
        raise ValueError("invalid row")
except ValueError as error:
    print("caller still sees:", error)
```

Output:

```text
BEGIN
insert row
COMMIT
BEGIN
ROLLBACK because of ValueError
caller still sees: invalid row
```

---

# 🤫 08. Suppressing Exceptions

**If `__exit__()` returns a truthy value, the exception is swallowed and the program continues after the `with` block.**
This is powerful and dangerous. Suppress only the specific exception types that you fully understand.

```python
class IgnoreMissingKey:

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        # True only for KeyError; everything else continues.
        return exc_type is not None and issubclass(exc_type, KeyError)


with IgnoreMissingKey():
    {}["missing"]
    print("this line is skipped")

print("program continues")
```

Output:

```text
program continues
```

### ⚠️ Common Mistake

`return self` or `return True` at the end of `__exit__()` hides **every** error, including bugs. When in doubt, return nothing.

---

# 🏗️ 09. Class-Based Context Managers

**A class is the right choice when the manager has state, configuration, or several methods.**

```python
from time import perf_counter, sleep


class Timer:
    """Measure how long a block takes."""

    def __init__(self, label):
        self.label = label
        self.elapsed = None

    def __enter__(self):
        self._start = perf_counter()
        # Returning self lets the caller read elapsed afterwards.
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.elapsed = perf_counter() - self._start


with Timer("sleep") as timer:
    sleep(0.05)

print(timer.label, timer.elapsed >= 0.04)
```

Output:

```text
sleep True
```

---

# ⚙️ 10. Generator-Based Context Managers

**`@contextmanager` turns a generator with exactly one `yield` into a context manager.**
Code before `yield` is the setup, the yielded value goes to `as`, and code after `yield` is the cleanup.
When the block raises, the exception appears **at the `yield` line**, so cleanup must be inside `finally`.

```python
from contextlib import contextmanager


@contextmanager
def temporary_setting(settings, key, value):
    old = settings[key]
    settings[key] = value

    try:
        yield settings
    finally:
        # Runs on success and on failure.
        settings[key] = old


settings = {"debug": False}

with temporary_setting(settings, "debug", True):
    print("inside:", settings)

print("after :", settings)
```

Output:

```text
inside: {'debug': True}
after : {'debug': False}
```

### Mapping to the protocol

```text
Before yield         → __enter__()
yield value          → return value of __enter__()
finally after yield  → __exit__()
except around yield  → handle or suppress the exception
```

---

# ⚠️ 11. The Missing `finally`

**Forgetting `try / finally` around `yield` is the most common bug in generator-based managers.**

```python
from contextlib import contextmanager


@contextmanager
def broken():
    print("open")
    yield
    print("close")          # skipped when the block fails


@contextmanager
def correct():
    print("open")
    try:
        yield
    finally:
        print("close")


for manager in (broken, correct):
    try:
        with manager():
            raise RuntimeError
    except RuntimeError:
        print("--")
```

Output:

```text
open
--
open
close
--
```

The generator must also `yield` exactly once. Zero or two yields raise `RuntimeError`.

---

# ⚖️ 12. Class or Generator?

| Situation | Prefer |
|---|---|
| Simple setup and cleanup | `@contextmanager` |
| The object has other methods or attributes | Class |
| Different behaviour for success and failure | Either; class is often clearer |
| Must be used again several times | Class |
| You already own a class with `close()` | Add `__enter__` / `__exit__` to it |

---

# 🧰 13. `contextlib.suppress`

**`suppress(*exceptions)` ignores the listed exceptions inside the block.**
It is clearer than `try / except / pass` when ignoring an error is truly intended.

```python
import os
from contextlib import suppress

with suppress(FileNotFoundError):
    os.remove("does-not-exist.tmp")

print("continues")
```

Output:

```text
continues
```

The block stops at the first suppressed exception; it does not continue with the next line **inside** the block. Keep only one operation in it.

---

# 🔒 14. `contextlib.closing`

**`closing(thing)` calls `thing.close()` at the end, for objects that have `close()` but do not support `with`.**

```python
from contextlib import closing


class LegacyConnection:

    def query(self):
        return "rows"

    def close(self):
        print("closed")


with closing(LegacyConnection()) as connection:
    print(connection.query())
```

Output:

```text
rows
closed
```

A very important real case: `sqlite3` connections. `with connection:` commits or rolls back but does **not** close the connection, so combine it with `closing()` (chapter 15).

---

# 📤 15. `redirect_stdout` and `nullcontext`

**`redirect_stdout` temporarily sends `print()` output elsewhere; `nullcontext` does nothing and stands in for an optional manager.**

```python
import io
from contextlib import nullcontext, redirect_stdout

buffer = io.StringIO()

with redirect_stdout(buffer):
    print("captured")

print(repr(buffer.getvalue()))


def write_report(lines, path=None):
    # Write to a file when a path is given, otherwise use a buffer
    # that must stay open for the caller.
    output = io.StringIO()
    manager = open(path, "w", encoding="utf-8") if path else nullcontext(output)

    with manager as target:
        target.write("\n".join(lines))

    return output.getvalue()


print(write_report(["a", "b"]))
```

Output:

```text
'captured\n'
a
b
```

---

# 🧺 16. `ExitStack`

**`ExitStack` collects an unknown number of context managers or cleanup functions and releases them in reverse order.**
Use it when the number of resources is known only at runtime.

```python
from contextlib import ExitStack
from pathlib import Path

names = ["one.txt", "two.txt", "three.txt"]

with ExitStack() as stack:
    files = [
        stack.enter_context(open(name, "w", encoding="utf-8"))
        for name in names
    ]
    # Any function can be registered as cleanup.
    stack.callback(print, "cleanup callback")

    for file in files:
        file.write(file.name)

print(all(file.closed for file in files))
print(Path("two.txt").read_text(encoding="utf-8"))
```

Output:

```text
cleanup callback
True
two.txt
```

If opening the third file fails, the first two are still closed correctly.

---

# 🔁 17. Single-Use, Reusable, and Reentrant Managers

**Most context managers can be used only once, some can be used again later, and a few can even be nested inside themselves.**

| Kind | Meaning | Example |
|---|---|---|
| Single-use | One `with` only | Files, `@contextmanager` objects |
| Reusable | Several `with` blocks, one after another | `threading.Lock` |
| Reentrant | May be nested inside itself | `threading.RLock`, `suppress` |

```python
from contextlib import contextmanager


@contextmanager
def once():
    yield "value"


manager = once()

with manager as value:
    print(value)

try:
    with manager:
        pass
except (AttributeError, RuntimeError):
    # The exact exception type is an implementation detail.
    print("second use failed")
```

Output:

```text
value
second use failed
```

Call the factory again for each `with`: `with once():`.

⚠️ Nesting a plain `Lock` inside itself in one thread does not raise; it waits forever (a deadlock).

---

# 🎀 18. Context Managers as Decorators

**Objects created by `@contextmanager` can also decorate a function, which wraps the whole function body.**

```python
from contextlib import contextmanager


@contextmanager
def step(name):
    print(f"start {name}")
    try:
        yield
    finally:
        print(f"end {name}")


@step("backup")
def backup():
    print("copying files")


backup()
```

Output:

```text
start backup
copying files
end backup
```

For a class-based manager, inherit from `contextlib.ContextDecorator`.

---

# ⚡ 19. Asynchronous Context Managers

**`async with` is used when the setup or the cleanup must `await` something, such as opening a network connection.**
The protocol uses `__aenter__()` and `__aexit__()`, and `contextlib` offers `@asynccontextmanager`. Chapter 14 explains `async` in detail.

```python
import asyncio
from contextlib import asynccontextmanager


@asynccontextmanager
async def connection(name):
    await asyncio.sleep(0)            # pretend to connect
    print("connected", name)

    try:
        yield name
    finally:
        await asyncio.sleep(0)        # pretend to disconnect
        print("disconnected", name)


async def main():
    async with connection("db") as db:
        print("query on", db)


asyncio.run(main())
```

Output:

```text
connected db
query on db
disconnected db
```

---

# 📚 20. Context Managers You Already Use

| Code | Guarantees |
|---|---|
| `with open(path) as f:` | File is closed |
| `with lock:` | Lock is released |
| `with tempfile.TemporaryDirectory() as d:` | Directory is deleted |
| `with sqlite3_connection:` | Commit or rollback |
| `with ThreadPoolExecutor() as pool:` | Waits for all tasks |
| `with decimal.localcontext():` | Decimal settings are restored |
| `with pytest.raises(ValueError):` | The expected exception happened |
| `with requests.Session() as s:` | Connections are closed |

```python
import tempfile
from decimal import Decimal, localcontext
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "data.txt"
    path.write_text("temporary", encoding="utf-8")
    print(path.exists())

print(path.exists())

with localcontext() as context:
    context.prec = 5
    print(Decimal(1) / Decimal(3))
```

Output:

```text
True
False
0.33333
```

---

# 🧪 21. Complete Practical Example

**Atomic file writing:** readers never see a half-written file, because the new content replaces the old file only after everything succeeded.

```python
import json
import os
import tempfile
from contextlib import contextmanager
from pathlib import Path


@contextmanager
def atomic_write(path):
    """Write to a temporary file and replace the target on success."""
    path = Path(path)

    # Create the temporary file in the same directory, because a
    # rename is only atomic inside one filesystem.
    file = tempfile.NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        dir=path.parent,
        delete=False,
    )

    try:
        with file:
            yield file

        # The block succeeded and the file is closed: replace the target.
        os.replace(file.name, path)
    except BaseException:
        # Anything went wrong: remove the temporary file and re-raise.
        os.unlink(file.name)
        raise


def main():
    target = Path("settings.json")
    target.write_text('{"version": 1}', encoding="utf-8")

    # A successful update.
    with atomic_write(target) as file:
        json.dump({"version": 2}, file)

    print("after success:", target.read_text(encoding="utf-8"))

    # A failure in the middle of writing.
    try:
        with atomic_write(target) as file:
            file.write('{"version":')
            raise RuntimeError("power failure")
    except RuntimeError as error:
        print("error:", error)

    print("after failure:", target.read_text(encoding="utf-8"))
    print("leftovers:", [p.name for p in Path(".").glob("tmp*")])


if __name__ == "__main__":
    main()
```

Output:

```text
after success: {"version": 2}
error: power failure
after failure: {"version": 2}
leftovers: []
```

### Concepts Used

```text
Generator-based context manager
Nested with
Success path and failure path
Re-raising after cleanup
Atomic replacement
```

---

# ⚠️ 22. Common Mistakes

```text
❌ No try / finally around yield
❌ Returning True from __exit__() by accident
❌ Forgetting to return a value from __enter__() (as gives None)
❌ Using the resource after the with block
❌ Returning a lazy generator that still needs the closed file
❌ Doing too much work inside __enter__()
❌ Assuming that with sqlite3.connect(...) closes the connection
❌ Putting far more code in the block than needs the resource
```

### Lazy data outside the block

```python
from pathlib import Path

Path("data.txt").write_text("1\n2\n", encoding="utf-8")


def broken():
    with open("data.txt", encoding="utf-8") as file:
        return (int(line) for line in file)    # consumed after closing


def fixed():
    with open("data.txt", encoding="utf-8") as file:
        yield from (int(line) for line in file)


try:
    list(broken())
except ValueError as error:
    print(error)

print(list(fixed()))
```

Output:

```text
I/O operation on closed file.
[1, 2]
```

---

# 🌍 23. Real-Life Project Applications

```text
Databases
→ Transactions that commit or roll back

Files
→ Safe reading, atomic writing

Concurrency
→ Locks that are always released

Testing
→ Temporary folders, patched settings, expected errors

Observability
→ Timing and tracing a block

Web clients
→ Sessions and connection pools

AI / ML
→ torch.no_grad() disables gradient tracking in a block
```

---

# 🎤 24. Interview Perspective

### What is a context manager?

An object that defines setup and cleanup for a `with` block through `__enter__()` and `__exit__()`.

### `with` vs `try / finally`?

They give the same guarantee. `with` moves the cleanup into a reusable object, so callers cannot forget it.

### What happens if an exception occurs in a `with` block?

`__exit__()` receives its details. The exception continues unless `__exit__()` returns a truthy value.

### What does `as` receive?

The return value of `__enter__()`, which may be the manager itself, another object, or `None`.

### How does `@contextmanager` work?

It wraps a generator. Code before `yield` is the setup, code after it is the cleanup, and an exception from the block is raised at the `yield`.

### When is `ExitStack` useful?

When the number of resources is dynamic, or when cleanup functions must be registered step by step.

---

# 🧪 25. Final Self-Test — 35 Questions

> **Rule:** Close the notes and answer from memory.

```text
1. What is a resource?

2. What can happen when a resource is not released?

3. Why is cleanup after the work not enough?

4. Why does open() belong before try?

5. What does the with statement guarantee?

6. What happens on return inside a with block?

7. Does with create a new scope?

8. In which order are several managers released?

9. Which two methods form the protocol?

10. What does as receive?

11. What are the three parameters of __exit__()?

12. What are their values on success?

13. What happens when __exit__() returns True?

14. When is suppressing an exception acceptable?

15. Is __exit__() called if __enter__() fails?

16. Write a Timer class from memory.

17. How does @contextmanager map to the protocol?

18. Why is finally needed around yield?

19. What happens if the generator yields twice?

20. When do you prefer a class over a generator?

21. What does suppress() do after the exception?

22. What does closing() do?

23. What is nullcontext for?

24. What does redirect_stdout do?

25. When do you need ExitStack?

26. What is the difference between reusable and reentrant?

27. Why can an @contextmanager object not be used twice?

28. How can a context manager decorate a function?

29. When do you need async with?

30. Does a sqlite3 connection close at the end of with?

31. What is an atomic write?

32. Why must the temporary file be in the same directory?

33. Why does returning a generator from a with block fail?

34. Name five context managers from the standard library.

35. How would you implement commit and rollback?
```

---

# 🏋️ 26. Practice Problems

```text
1. Write change_directory(path) that returns to the old directory.
2. Write a class Indenter: nested with blocks increase indentation.
3. Write log_errors(name) that prints the error and re-raises it.
4. Write a Pool of connections where with pool.connection() borrows
   a connection and always returns it.
```

### Solutions

```python
import os
from contextlib import contextmanager
from pathlib import Path


# 1. Restore the working directory. (Python 3.11+ has contextlib.chdir.)
@contextmanager
def change_directory(path):
    old = Path.cwd()
    os.chdir(path)
    try:
        yield
    finally:
        os.chdir(old)


Path("work").mkdir(exist_ok=True)
before = Path.cwd()
with change_directory("work"):
    print(Path.cwd().name)
print(Path.cwd() == before)


# 2. Reentrant class: the same object is nested inside itself.
class Indenter:
    def __init__(self):
        self.level = 0

    def __enter__(self):
        self.level += 1
        return self

    def __exit__(self, *exc_info):
        self.level -= 1

    def print(self, text):
        print("  " * self.level + text)


with Indenter() as indent:
    indent.print("one")
    with indent:
        indent.print("two")
    indent.print("one again")


# 3. Report and re-raise.
@contextmanager
def log_errors(name):
    try:
        yield
    except Exception as error:
        print(f"{name} failed: {error}")
        raise


try:
    with log_errors("import"):
        int("x")
except ValueError:
    print("handled by caller")


# 4. Borrow and return.
class Pool:
    def __init__(self, connections):
        self.free = list(connections)

    @contextmanager
    def connection(self):
        connection = self.free.pop()
        try:
            yield connection
        finally:
            self.free.append(connection)


pool = Pool(["c1", "c2"])
with pool.connection() as connection:
    print(connection, len(pool.free))
print(len(pool.free))
```

Output:

```text
work
True
  one
    two
  one again
import failed: invalid literal for int() with base 10: 'x'
handled by caller
c2 1
2
```

---

# ⚡ 27. Quick Revision

```text
RESOURCE
→ Acquire, use, release

WITH
→ Guaranteed cleanup

__ENTER__
→ Setup, returns the value for as

__EXIT__
→ Cleanup, sees the exception

RETURN TRUE
→ Swallows the exception

@CONTEXTMANAGER
→ setup, yield, finally cleanup

SUPPRESS
→ Ignore chosen exceptions

CLOSING
→ Calls close()

EXITSTACK
→ Dynamic number of resources

ASYNC WITH
→ Setup or cleanup that awaits
```

---

# 🧠 28. Final Mental Model

```text
with manager as value:
        │
        ↓
   __enter__()  ──→ value
        │
        ↓
      block
   ┌────┴─────┐
success     exception
   │           │
   ↓           ↓
__exit__(None…) __exit__(type, value, tb)
   │           │
   │       ┌───┴────┐
   │    truthy    falsy
   │       │        │
   ↓       ↓        ↓
 continue continue  exception continues
```

---

# ✅ 29. Chapter Completion Checklist

```text
FOUNDATION
☐ Resource management
☐ try / finally
☐ with
☐ Multiple managers

PROTOCOL
☐ __enter__()
☐ __exit__() parameters
☐ Suppressing exceptions
☐ Commit and rollback pattern

WRITING MANAGERS
☐ Class-based
☐ Generator-based
☐ finally around yield
☐ Choosing between them

CONTEXTLIB
☐ suppress
☐ closing
☐ redirect_stdout
☐ nullcontext
☐ ExitStack

ADVANCED
☐ Reusable and reentrant
☐ Manager as decorator
☐ async with

REVISION
☐ I solved the practice problems.
☐ I can answer the 35 self-test questions.
```

---

# 🚀 Next Chapter

```text
11. Memory Management & Python Internals
        ↓
12. Modern Python Features
        ↓
13. Context Managers
        ↓
14. Concurrency & Asynchronous Python
```

> **Detailed learning:** `13_Context_Managers.md`
>
> **Next revision:** `13_Revision_Context_Managers.md`
>
> **Next chapter:** `14_Concurrency_Async.md`

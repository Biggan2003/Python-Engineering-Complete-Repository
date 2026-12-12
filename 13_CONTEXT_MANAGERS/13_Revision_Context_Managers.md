# 🐍 Python Engineering — 13. Revision: Context Managers

> **Purpose:** Quick but concept-rich revision of `with`, the context manager protocol, and `contextlib`.
>
> Read this file after completing `13_Context_Managers.md`.
>
> **Rule:** Understand the concept first, then scan the code.

---

# 🧭 Complete Mental Map

```text
Context Managers
│
├── Resource Management
├── with Statement
├── __enter__ / __exit__
├── Exception Handling in __exit__
├── Class-Based Managers
├── Generator-Based Managers
├── contextlib
│   ├── suppress
│   ├── closing
│   ├── nullcontext
│   └── ExitStack
│
└── Async Context Managers
```

---

# 🧰 01. Why They Exist

```text
Acquire → Use → Release, always
```

Cleanup must happen on success, on exception, and on an early `return`. `with` guarantees all three.

---

# 🚪 02. `with`

```python
from pathlib import Path

with open("a.txt", "w", encoding="utf-8") as file:
    file.write("hello")

print(file.closed, Path("a.txt").read_text(encoding="utf-8"))  # True hello
```

Several managers close in **reverse** order: `with A() as a, B() as b:`.

---

# 🔬 03. The Protocol

| Method | Job |
|---|---|
| `__enter__()` | Setup; its return value goes to `as` |
| `__exit__(type, value, tb)` | Cleanup; arguments are `None` on success |

```python
class Transaction:
    def __enter__(self):
        print("BEGIN")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("COMMIT" if exc_type is None else "ROLLBACK")


with Transaction():
    print("work")
```

Output:

```text
BEGIN
work
COMMIT
```

---

# 🤫 04. Suppression

```text
__exit__ returns falsy (None)  → the exception continues
__exit__ returns truthy        → the exception is swallowed
```

Return nothing unless suppression is intended.

---

# ⚙️ 05. Generator-Based Template

Memorize this pattern:

```python
from contextlib import contextmanager


@contextmanager
def managed(name):
    print("setup", name)
    try:
        yield name
    finally:
        print("cleanup", name)


with managed("db") as value:
    print("use", value)
```

Output:

```text
setup db
use db
cleanup db
```

⚠️ Without `finally`, the cleanup is skipped when the block fails.

---

# ⚖️ 06. Class or Generator?

```text
Simple setup + cleanup       → @contextmanager
State, methods, reuse        → class
```

---

# 🧰 07. `contextlib` Tools

| Tool | Use |
|---|---|
| `suppress(Error)` | Ignore a chosen exception |
| `closing(obj)` | Call `obj.close()` |
| `redirect_stdout(target)` | Capture `print()` |
| `nullcontext(value)` | Optional manager that does nothing |
| `ExitStack()` | Dynamic number of resources |
| `chdir(path)` | Temporary working directory (3.11+) |

---

# 🔁 08. Reuse

```text
Single-use → files, @contextmanager objects
Reusable   → Lock
Reentrant  → RLock, suppress
```

---

# ⚡ 09. Async

`async with` uses `__aenter__()` / `__aexit__()`, or `@asynccontextmanager`. Needed when setup or cleanup must `await`.

---

# 🚫 10. Common Mistakes

```text
❌ yield without try / finally
❌ return True in __exit__() by accident
❌ __enter__() that returns nothing when "as" is used
❌ Using a file after the block
❌ Returning a lazy generator over a closed file
❌ Expecting with sqlite3 connection to close it
```

---

# 🎤 11. Interview Quick Fire

```text
Q: What is a context manager?
A: An object with __enter__ and __exit__ that guarantees cleanup.

Q: What does as receive?
A: The return value of __enter__().

Q: How is an exception hidden?
A: __exit__() returns a truthy value.

Q: When is ExitStack used?
A: When the number of resources is known only at runtime.
```

---

# 🧪 12. Final Self-Test

```text
1. What three endings does with protect against?

2. Write the protocol methods from memory.

3. What does each __exit__ argument contain?

4. Write a transaction manager.

5. Write a timer as a class and as a generator.

6. Why is finally required around yield?

7. What happens if __enter__ raises?

8. When should an exception be suppressed?

9. What do closing and suppress do?

10. What is the release order of several managers?

11. Why can a generator-based manager be used only once?

12. When do you need async with?

13. Explain an atomic file write.

14. Why does a returned generator fail after the with block?
```

---

# ⚡ 13. One-Minute Revision

```text
WITH
→ Cleanup is guaranteed

ENTER
→ Prepare and return

EXIT
→ Clean and decide about the exception

YIELD
→ The block runs here

FINALLY
→ Cleanup on every path

EXITSTACK
→ Many resources
```

---

# ✅ 14. Chapter Completion Checklist

```text
CONTEXT MANAGERS
☐ with
☐ __enter__ / __exit__
☐ Suppression
☐ Class-based
☐ Generator-based
☐ contextlib tools
☐ ExitStack
☐ async with
☐ Common mistakes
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
13. Revision — Context Managers
        ↓
14. Concurrency & Asynchronous Python
```

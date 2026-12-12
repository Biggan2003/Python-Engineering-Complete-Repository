# 🐍 Python Engineering — 11. Revision: Memory Management & Python Internals

> **Purpose:** Quick but concept-rich revision of references, copying, memory, and execution.
>
> Read this file after completing `11_Memory_Python_Internals.md`.
>
> **Rule:** Understand the concept first, then scan the code.

---

# 🧭 Complete Mental Map

```text
Memory & Python Internals
│
├── Object Model
├── Names & References
├── Identity vs Equality
├── Mutability
├── Argument Passing
├── Shallow & Deep Copy
├── Reference Counting
├── Garbage Collection
├── Weak References
├── Interning
├── Namespaces & LEGB
├── Bytecode & Frames
└── Measuring
```

---

# 🧱 01. Object Model

Every value is an object with an **identity**, a **type**, and a **value**. Only the value of a mutable object can change.

```text
id(obj)    → identity
type(obj)  → type
```

---

# 🏷️ 02. Names Refer to Objects

```python
a = [1]
b = a            # same object
b.append(2)      # mutation: a sees it
b = [9]          # rebinding: a does not

print(a, b)  # [1, 2] [9]
```

---

# 🔍 03. `is` vs `==`

| `is` | `==` |
|---|---|
| Same object | Equal value |
| Cannot be customized | Uses `__eq__` |
| For `None` and sentinels | For everything else |

---

# 🧊 04. Mutable vs Immutable

```text
Immutable → int, float, bool, str, bytes, tuple, frozenset, None
Mutable   → list, dict, set, bytearray, most class instances
```

A tuple can still contain a mutable object.

---

# 📬 05. Argument Passing

The reference is passed ("call by sharing").

```python
def change(items):
    items.append(1)   # visible to the caller
    items = []        # not visible


values = []
change(values)
print(values)  # [1]
```

---

# 📋 06. Copying

```python
import copy

original = [[1]]
shallow = copy.copy(original)
deep = copy.deepcopy(original)

original[0].append(2)

print(shallow)  # [[1, 2]]
print(deep)     # [[1]]
```

| Operation | Outer | Inner |
|---|---|---|
| `b = a` | Shared | Shared |
| Shallow | New | Shared |
| Deep | New | New |

---

# 🔢 07. Reference Counting and GC

```text
Count reaches 0     → freed immediately (CPython)
Cycle of objects    → freed later by gc
del name            → removes the name, not the object
__del__             → unreliable; use with
```

---

# 🪶 08. Weak References

Refer to an object **without keeping it alive**. Good for caches (`WeakValueDictionary`) and observers.

---

# 💧 09. Memory Leaks

```text
Growing global containers
Unlimited caches
Handlers never removed
Closures holding large data
```

---

# 🪙 10. Interning

CPython caches integers from **−5 to 256** and many identifier-like strings. Never depend on it; use `==`.

---

# 🗂️ 11. Namespaces and LEGB

```text
Local → Enclosing → Global → Built-in
```

- A name assigned anywhere in a function is local in the **whole** function.
- Class attributes are not in the scope of methods: use `self.x`.

---

# ⚙️ 12. Execution

```text
Source → Tokens → AST → Bytecode → Virtual Machine
```

```text
__pycache__  → cached bytecode of imported modules; faster startup only
Frame        → locals + position of one call
Traceback    → the stack of frames at an exception
```

---

# 📏 13. Measuring

| Tool | Measures |
|---|---|
| `sys.getsizeof()` | One object, shallow |
| `tracemalloc` | Where memory was allocated |
| `timeit` | Small code pieces |
| `cProfile` | Whole program by function |
| `dis` | Bytecode |

---

# 🚫 14. Common Mistakes

```text
❌ b = a as a "copy"
❌ [[0] * 3] * 3
❌ x is 1000
❌ def f(items=[])
❌ Cleanup in __del__
❌ Optimizing without measuring
```

---

# 🎤 15. Interview Quick Fire

```text
Q: How does CPython free memory?
A: Reference counting, plus gc for cycles.

Q: Pass by value or by reference?
A: The object reference is passed (call by sharing).

Q: Is Python compiled?
A: To bytecode, which the virtual machine interprets.

Q: Why is a tuple sometimes unhashable?
A: Because it contains an unhashable object.

Q: What does __slots__ do?
A: Replaces the instance dictionary with fixed storage.
```

---

# 🧪 16. Final Self-Test

```text
1. Explain names, references, and objects.

2. Show mutation and rebinding in four lines.

3. Explain is vs ==.

4. Explain the result of t[0] += [1] when t is a tuple.

5. Explain call by sharing.

6. Why are mutable defaults shared?

7. Compare shallow and deep copy.

8. How does reference counting work?

9. Why is a garbage collector still needed?

10. What does del do?

11. Give two uses of weak references.

12. Why is interning not something to rely on?

13. Why does UnboundLocalError happen?

14. Describe the path from source code to execution.

15. What is __pycache__ for?

16. How would you investigate growing memory?
```

---

# ⚡ 17. One-Minute Revision

```text
ASSIGN
→ Bind a name

MUTATE
→ Change the object

COPY
→ New outside

DEEPCOPY
→ New everywhere

REFCOUNT
→ Zero means freed

GC
→ Cycles

LEGB
→ Name search order

BYTECODE
→ What runs
```

---

# ✅ 18. Chapter Completion Checklist

```text
MEMORY & INTERNALS
☐ Object model
☐ References
☐ Identity vs equality
☐ Mutability
☐ Argument passing
☐ Copying
☐ Reference counting
☐ Garbage collection
☐ Weak references
☐ Interning
☐ LEGB
☐ Bytecode
☐ Measuring tools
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
11. Revision — Memory Management & Python Internals
        ↓
12. Modern Python Features
```

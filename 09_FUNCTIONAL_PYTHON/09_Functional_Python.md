# 🐍 Python Engineering — 09. Functional Python

> **Purpose:** Learn to build programs from small, predictable functions that transform data, instead of long procedures that change shared state.
>
> This chapter moves from first-class functions to higher-order functions, pure functions, `map()`, `filter()`, `reduce()`, closures, composition, immutability, and practical functional patterns.
>
> **Important:** Python is not a purely functional language. The goal is to borrow the functional ideas that make code easier to read, test, and reuse — not to avoid classes and loops.

---

# 🗺️ Chapter Roadmap

```text
09. Functional Python
│
├── 01. Foundations
│   ├── What is Functional Programming?
│   ├── First-Class Functions
│   └── Higher-Order Functions
│
├── 02. Predictable Functions
│   ├── Pure Functions
│   ├── Side Effects
│   └── Immutability
│
├── 03. Core Tools
│   ├── Lambda Expressions
│   ├── map()
│   ├── filter()
│   ├── reduce()
│   └── any() / all() / sum()
│
├── 04. Building Functions from Functions
│   ├── Closures
│   ├── Partial Application
│   ├── Function Composition
│   └── Pipelines
│
├── 05. Patterns
│   ├── Dispatch Tables
│   ├── operator Module
│   ├── Strategy Functions
│   └── Functional Core, Imperative Shell
│
└── 06. Engineering Practices
    ├── Comprehension vs map / filter
    ├── When Not to Use It
    └── Practical Example
```

---

# 🧠 01. What Is Functional Programming?

**Functional programming is a style of programming in which programs are built mainly by combining functions that take values and return new values.**
Instead of describing step by step how shared variables change, you describe how input data is transformed into output data.
Python supports several styles at once: procedural, object-oriented, and functional. Professional code usually mixes them.
The functional style is strongest where data flows through clear steps, such as parsing, validating, filtering, and summarizing.

```text
 Input data
     ↓
 Function A
     ↓
 Function B
     ↓
 Function C
     ↓
Output data
```

### Imperative vs functional

```python
prices = [120, 80, 45, 200]

# Imperative: describe each step and change a variable.
total = 0
for price in prices:
    if price >= 100:
        total += price

print(total)

# Functional: describe the result as a transformation.
print(sum(price for price in prices if price >= 100))
```

Output:

```text
320
320
```

Both are correct. The second version has no variable that changes over time, so there is less to keep in your head.

---

# 🎯 02. Why Learn the Functional Style?

**Functional ideas reduce the number of things that can change, and code with fewer changing parts is easier to understand.**
A function that depends only on its arguments can be tested with one line and reused anywhere.
The same idea appears in pandas, PySpark, SQL, React, and stream processing, so learning it once helps in many tools.

```text
Easier testing
→ Same input always gives the same output

Easier debugging
→ Each step can be checked alone

Easier reuse
→ Small functions combine into bigger ones

Safer concurrency
→ No shared state means no race on that state
```

---

# 🥇 03. First-Class Functions

**In Python, functions are first-class objects: they can be stored, passed, and returned exactly like any other value.**
`def` creates a function object and binds it to a name. The name is only a label, so a function can have several names.
The difference between `greet` and `greet()` is essential: the first is the function object, the second calls it.
Everything else in this chapter depends on this single idea.

```python
def greet(name):
    return f"Hello, {name}"


# Assign the function object to another name. No call happens here.
say_hello = greet

print(say_hello("Alice"))
print(say_hello is greet)
print(greet.__name__)
```

Output:

```text
Hello, Alice
True
greet
```

### Functions inside data structures

```python
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


# The dictionary stores function objects, not results.
operations = {"+": add, "-": subtract}

print(operations["+"](10, 3))
print(operations["-"](10, 3))
```

Output:

```text
13
7
```

### ⚠️ Common Mistake

```text
callback = process      → passes the function
callback = process()    → calls it now and passes the result
```

---

# 🏗️ 04. Higher-Order Functions

**A higher-order function takes another function as an argument, returns a function, or does both.**
It lets you separate *what stays the same* from *what changes*. The common structure is written once, and the varying behaviour is passed in.
You have already used higher-order functions: `sorted(key=...)`, `max(key=...)`, `map()`, and `filter()`.

### Accepting a function

```python
def apply_to_all(values, operation):
    # The loop is written once; the behaviour is supplied by the caller.
    return [operation(value) for value in values]


def double(number):
    return number * 2


print(apply_to_all([1, 2, 3], double))
print(apply_to_all(["a", "b"], str.upper))
```

Output:

```text
[2, 4, 6]
['A', 'B']
```

### Returning a function

```python
def power_of(exponent):
    def calculate(number):
        return number ** exponent

    return calculate


square = power_of(2)
cube = power_of(3)

print(square(5), cube(5))
```

Output:

```text
25 125
```

### Built-in higher-order functions

```python
employees = [("Alice", 5200), ("Bob", 4100), ("Charlie", 6800)]

print(max(employees, key=lambda employee: employee[1]))
print(sorted(employees, key=lambda employee: employee[1])[0])
```

Output:

```text
('Charlie', 6800)
('Bob', 4100)
```

---

# 💧 05. Pure Functions

**A pure function always returns the same output for the same input and has no side effects.**
It reads nothing except its arguments and changes nothing outside itself.
Because of this, a pure function can be cached, tested without setup, and run in any order.

```python
# Pure: depends only on its arguments.
def apply_tax(price, rate):
    return price + price * rate


print(apply_tax(100, 0.15))
print(apply_tax(100, 0.15))
```

Output:

```text
115.0
115.0
```

### An impure version

```python
tax_rate = 0.15


# Impure: the result depends on a global that anyone can change.
def apply_tax(price):
    return price + price * tax_rate


print(apply_tax(100))
tax_rate = 0.20
print(apply_tax(100))
```

Output:

```text
115.0
120.0
```

The same call produced two different results. In a large program, finding *who changed the global* can take hours.

### Two conditions for purity

| Condition | Question to ask |
|---|---|
| Deterministic | Will the same arguments always give the same result? |
| No side effects | Does anything outside the function change? |

---

# 🌊 06. Side Effects

**A side effect is any observable change a function makes outside its return value.**
Printing, writing files, changing a global, modifying an argument, sending a request, and updating a database are all side effects.
Side effects are not bad; a program without them would be useless. The goal is to keep them **visible and in few places**.

```python
# Hidden side effect: the caller's list is modified.
def add_bonus(scores):
    for index in range(len(scores)):
        scores[index] += 5
    return scores


original = [70, 80]
add_bonus(original)
print(original)


# No side effect: a new list is returned.
def with_bonus(scores):
    return [score + 5 for score in scores]


original = [70, 80]
print(with_bonus(original))
print(original)
```

Output:

```text
[75, 85]
[75, 85]
[70, 80]
```

### Hidden inputs are a problem too

```python
from datetime import date


# Hard to test: the result depends on the day it runs.
def is_expired(expiry):
    return expiry < date.today()


# Easy to test: the "hidden input" became a parameter.
def is_expired_on(expiry, today):
    return expiry < today


print(is_expired_on(date(2026, 1, 1), today=date(2026, 6, 1)))
```

Output:

```text
True
```

### Best Practice

Pass the current time, random generators, and configuration **into** your logic instead of reading them inside it.

---

# 🧊 07. Immutability Concepts

**Immutability means that a value is never changed after creation; a "change" produces a new value instead.**
When data cannot change, two parts of a program can share it without fear.
Python does not force immutability, but it gives you tools for it: tuples, frozensets, strings, and frozen dataclasses.

```python
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class User:
    name: str
    active: bool = True


user = User("Alice")

# replace() builds a new object and leaves the original untouched.
inactive = replace(user, active=False)

print(user)
print(inactive)
```

Output:

```text
User(name='Alice', active=True)
User(name='Alice', active=False)
```

### Updating common structures without mutation

| Structure | Mutating | Returns a new value |
|---|---|---|
| List add | `items.append(x)` | `[*items, x]` |
| List sort | `items.sort()` | `sorted(items)` |
| Dict update | `data["a"] = 1` | `{**data, "a": 1}` or `data \| {"a": 1}` |
| Set add | `tags.add(x)` | `tags \| {x}` |

### ⚠️ The cost

Copying a large list for every small change is slow: building a list of `n` items this way takes O(n²) time. Inside one function, a local mutable list is perfectly fine. What matters is that **callers** cannot see the mutation.

---

# ⚡ 08. Lambda Expressions

**A lambda is a small anonymous function limited to a single expression, whose value is returned automatically.**
It is most useful as a short argument to another function, where a full `def` would add noise.
A lambda cannot contain statements such as `return`, `if` blocks, loops, or assignments with `=`.

```python
students = [
    {"name": "Alice", "score": 82},
    {"name": "Bob", "score": 95},
    {"name": "Charlie", "score": 82},
]

# Sort by score descending, then by name ascending.
ranked = sorted(students, key=lambda s: (-s["score"], s["name"]))

print([student["name"] for student in ranked])
```

Output:

```text
['Bob', 'Alice', 'Charlie']
```

The key returns a **tuple**, so Python compares the first element and uses the second only to break ties.

### When to stop using lambda

```text
Needs a name          → use def
Needs a docstring     → use def
Longer than one line  → use def
Used more than once   → use def
```

---

# 🗺️ 09. `map()`

**`map(function, iterable)` applies a function to every item and produces the results lazily.**
It returns an iterator, not a list, so nothing is calculated until you ask for values.
It is clearest when the function already exists; otherwise a comprehension usually reads better.

```python
raw = ["10", "20", "30"]

numbers = map(int, raw)

print(numbers.__class__.__name__)
print(list(numbers))
print(list(numbers))
```

Output:

```text
map
[10, 20, 30]
[]
```

The second `list()` is empty because an iterator can be consumed **only once**. This is one of the most common surprises with `map()`.

### Several iterables

```python
prices = [10, 20, 30]
quantities = [1, 2, 3]

print(list(map(lambda price, quantity: price * quantity, prices, quantities)))
```

Output:

```text
[10, 40, 90]
```

`map()` stops at the shortest iterable, exactly like `zip()`.

---

# 🔍 10. `filter()`

**`filter(function, iterable)` keeps only the items for which the function returns a truthy value.**
Like `map()`, it is lazy and returns a one-use iterator.
Passing `None` instead of a function keeps the items that are truthy themselves.

```python
ages = [12, 18, 25, 9, 40]

print(list(filter(lambda age: age >= 18, ages)))

values = ["Python", "", None, 0, "AI"]
print(list(filter(None, values)))
```

Output:

```text
[18, 25, 40]
['Python', 'AI']
```

### ⚠️ Common Mistake

`filter(None, values)` also removes `0`. If zero is valid data, test for `None` explicitly:

```python
readings = [3, 0, None, 7]

print([reading for reading in readings if reading is not None])
```

Output:

```text
[3, 0, 7]
```

---

# 🧮 11. `reduce()`

**`reduce(function, iterable, initial)` combines all items into a single value by applying a two-argument function repeatedly.**
It lives in `functools` because it is needed less often than `map()` and `filter()`.
Always consider a ready-made reduction first: `sum()`, `max()`, `min()`, `any()`, `all()`, `math.prod()`, or `"".join()`.

```python
from functools import reduce

numbers = [1, 2, 3, 4]

print(reduce(lambda total, number: total * number, numbers, 1))
```

Output:

```text
24
```

### How it works

```text
start = 1

1 * 1 → 1
1 * 2 → 2
2 * 3 → 6
6 * 4 → 24
```

### Why the initial value matters

```python
from functools import reduce

print(reduce(lambda a, b: a + b, [], 0))

try:
    reduce(lambda a, b: a + b, [])
except TypeError as error:
    print(error)
```

Output:

```text
0
reduce() of empty iterable with no initial value
```

Provide the initial value whenever the input could be empty.

---

# ✅ 12. `any()` and `all()`

**`any()` returns `True` if at least one item is truthy; `all()` returns `True` if every item is truthy.**
Both stop as soon as the answer is known, which is called **short-circuiting**.
Combined with a generator expression they replace many flag-variable loops.

```python
passwords = ["secret123", "python", "x"]

print(any(len(password) < 3 for password in passwords))
print(all(password.isalnum() for password in passwords))
print(all([]), any([]))
```

Output:

```text
True
True
True False
```

### Why is `all([])` True?

No item exists that breaks the rule. This is logical but can hide a bug: `all(test_passed)` is `True` when there were **no tests**.

---

# ⚖️ 13. Comprehension vs `map()` / `filter()`

**Comprehensions are usually the more readable choice in Python, while `map()` is convenient when a named function already exists.**
The performance difference is small and should rarely decide. Choose the version a teammate understands fastest.

```python
words = ["  python ", "ai", "  data"]

# Good use of map(): the function already exists.
print(list(map(str.strip, words)))

# Hard to read: map + filter + two lambdas.
print(list(map(lambda w: w.strip().upper(), filter(lambda w: len(w.strip()) > 2, words))))

# The same logic as a comprehension.
print([word.strip().upper() for word in words if len(word.strip()) > 2])
```

Output:

```text
['python', 'ai', 'data']
['PYTHON', 'DATA']
['PYTHON', 'DATA']
```

| Situation | Prefer |
|---|---|
| Existing one-argument function | `map(function, items)` |
| Expression or condition | Comprehension |
| Very large data, used once | Generator expression |
| Several steps or error handling | A normal loop or named functions |

---

# 🔐 14. Closures

**A closure is a function that remembers variables from the scope where it was created, even after that scope has finished.**
It is a lightweight way to create a function with private, remembered configuration.
The remembered variables are stored in *cells*, which you can inspect through `__closure__`.

```python
def make_discount(percent):
    def apply(price):
        # percent is remembered from the enclosing scope.
        return price * (100 - percent) / 100

    return apply


student = make_discount(20)
member = make_discount(5)

print(student(200), member(200))
print(student.__closure__[0].cell_contents)
```

Output:

```text
160.0 190.0
20
```

### Closures with state: `nonlocal`

```python
def make_counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment


first = make_counter()
second = make_counter()

print(first(), first(), second())
```

Output:

```text
1 2 1
```

Each call to `make_counter()` creates a **separate** `count`.

### Closure or class?

```text
One behaviour + small remembered state  → closure
Several methods or inspectable state    → class
```

---

# 🔧 15. Partial Application

**Partial application fixes some arguments of a function and returns a new function that needs only the rest.**
`functools.partial` does this without writing a wrapper function by hand.
It is useful when a library expects a callback with fewer parameters than your function has.

```python
from functools import partial


def send(channel, level, message):
    return f"[{channel}] {level}: {message}"


# Fix the first two arguments.
alert = partial(send, "email", "ERROR")

print(alert("Disk is full"))

# Keyword arguments can be fixed as well.
parse_binary = partial(int, base=2)
print(parse_binary("1010"))
```

Output:

```text
[email] ERROR: Disk is full
10
```

### `partial` avoids the late-binding trap

`partial` stores the value **immediately**, while a lambda created in a loop looks the variable up later.

```python
from functools import partial

lambdas = [lambda: n for n in range(3)]
partials = [partial(lambda value: value, n) for n in range(3)]

print([function() for function in lambdas])
print([function() for function in partials])
```

Output:

```text
[2, 2, 2]
[0, 1, 2]
```

---

# 🔗 16. Function Composition

**Function composition combines functions so that the output of one becomes the input of the next.**
Mathematically, composing `f` and `g` gives `f(g(x))`, which reads from the inside out.
Python has no composition operator, but a small `pipe()` helper gives left-to-right reading order.

```python
from functools import reduce


def pipe(value, *functions):
    # Feed the value through each function, from left to right.
    return reduce(lambda current, function: function(current), functions, value)


def remove_spaces(text):
    return text.strip()


def lowercase(text):
    return text.lower()


def to_slug(text):
    return "-".join(text.split())


title = "  Learn Functional Python  "

print(to_slug(lowercase(remove_spaces(title))))
print(pipe(title, remove_spaces, lowercase, to_slug))
```

Output:

```text
learn-functional-python
learn-functional-python
```

### Rule for composable functions

Each function should take **one main value** and return **one value** of the type the next function expects.

---

# 🚰 17. Data Pipelines with Generators

**A functional pipeline passes data through several small steps, and with generators each item flows through without storing the whole dataset.**
Every step has one job, so steps can be tested, replaced, or reordered separately.
Generators are covered fully in chapter 10; here the focus is on the structure.

```python
lines = ["alice,82", "bob,invalid", "charlie,95", ""]


def parse(rows):
    for row in rows:
        name, _, score = row.partition(",")
        yield name, score


def only_valid(records):
    return ((name, int(score)) for name, score in records if score.isdigit())


def passed(records, minimum):
    return (record for record in records if record[1] >= minimum)


# Nothing runs until list() asks for values.
print(list(passed(only_valid(parse(lines)), minimum=90)))
```

Output:

```text
[('charlie', 95)]
```

---

# 🧭 18. Dispatch Tables

**A dispatch table is a dictionary that maps a key to the function that handles it.**
It replaces a long `if / elif` chain when every branch has the same shape.
New behaviour is added by adding one entry, not by editing a growing function.

```python
def area_square(side):
    return side * side


def area_circle(radius):
    return round(3.14159 * radius * radius, 2)


AREA = {
    "square": area_square,
    "circle": area_circle,
}


def area(shape, size):
    try:
        handler = AREA[shape]
    except KeyError:
        raise ValueError(f"Unknown shape: {shape}") from None

    return handler(size)


print(area("square", 4))
print(area("circle", 2))
```

Output:

```text
16
12.57
```

Only the dictionary lookup is inside `try`. If the handler itself raised a `KeyError`, it would not be mistaken for an unknown shape.

---

# 🧰 19. The `operator` Module

**The `operator` module provides Python's operators as ready-made functions.**
It is useful whenever a higher-order function needs an operation such as "add", "get item", or "get attribute".
`itemgetter` and `attrgetter` are clear, fast replacements for short lambdas.

```python
from functools import reduce
from operator import itemgetter, mul

print(reduce(mul, [2, 3, 4], 1))

rows = [("Bob", "IT", 30), ("Alice", "HR", 25), ("Carl", "HR", 41)]

# Sort by department first, then by age.
print(sorted(rows, key=itemgetter(1, 2)))
```

Output:

```text
24
[('Alice', 'HR', 25), ('Carl', 'HR', 41), ('Bob', 'IT', 30)]
```

---

# 🎛️ 20. Strategy Functions

**Passing a function as a strategy lets the caller choose the algorithm without changing the code that uses it.**
In many languages this pattern needs an interface and several classes. In Python a plain function is often enough.

```python
def no_discount(total):
    return total


def seasonal(total):
    return total * 0.9


def bulk(total):
    return total * 0.8 if total >= 1000 else total


def checkout(total, discount=no_discount):
    # checkout() does not know which rule it is applying.
    return round(discount(total), 2)


print(checkout(1200))
print(checkout(1200, discount=seasonal))
print(checkout(1200, discount=bulk))
```

Output:

```text
1200
1080.0
960.0
```

---

# 🏛️ 21. Functional Core, Imperative Shell

**This architecture keeps the decisions in pure functions and pushes input, output, and state changes to a thin outer layer.**
The core contains business rules and needs no mocks to test. The shell reads files, calls APIs, and saves results.
It is one of the most practical functional ideas for real backend and data projects.

```text
┌─────────────────────────────────────┐
│ Imperative Shell                    │
│ read file / call API / save / print │
│                                     │
│     ┌───────────────────────┐       │
│     │ Functional Core       │       │
│     │ validate / calculate  │       │
│     │ decide / transform    │       │
│     └───────────────────────┘       │
└─────────────────────────────────────┘
```

```python
# Core: pure decision, no printing and no sending.
def find_overdue(invoices, today):
    return [invoice for invoice in invoices if invoice["due"] < today]


# Shell: performs the side effects.
def main():
    invoices = [{"id": 1, "due": 5}, {"id": 2, "due": 20}]

    for invoice in find_overdue(invoices, today=10):
        print(f"Reminder sent for invoice {invoice['id']}")


main()
```

Output:

```text
Reminder sent for invoice 1
```

---

# 🧪 22. Complete Practical Example

This program analyses sales records with small pure functions and one impure entry point.

```python
from collections import defaultdict
from operator import itemgetter


# Raw data, as it might arrive from a CSV file.
RAW = [
    "2026-01-05,Dhaka,1200",
    "2026-01-06,Khulna,bad-value",
    "2026-01-07,Dhaka,800",
    "2026-01-08,Sylhet,450",
    "2026-01-09,Khulna,950",
]


# Convert one line into a record, or None when it is invalid.
def parse_line(line):
    date, city, amount = line.split(",")

    if not amount.isdigit():
        return None

    return {"date": date, "city": city, "amount": int(amount)}


# Remove the records that could not be parsed.
def drop_invalid(records):
    return [record for record in records if record is not None]


# Sum the amounts per city. The local dictionary is mutated,
# but callers never see that, so the function is still pure.
def total_by_city(records):
    totals = defaultdict(int)

    for record in records:
        totals[record["city"]] += record["amount"]

    return dict(totals)


# Return (city, total) pairs, highest total first.
def rank(totals):
    return sorted(totals.items(), key=itemgetter(1), reverse=True)


# Imperative shell: the only place that prints.
def main():
    records = drop_invalid(map(parse_line, RAW))

    for position, (city, total) in enumerate(rank(total_by_city(records)), start=1):
        print(f"{position}. {city}: {total}")

    print(f"Skipped: {len(RAW) - len(records)}")


if __name__ == "__main__":
    main()
```

Output:

```text
1. Dhaka: 2000
2. Khulna: 950
3. Sylhet: 450
Skipped: 1
```

### Concepts Used

```text
Pure functions
map()
Comprehension
Local mutation only
itemgetter as a key
Functional core, imperative shell
```

---

# ⚠️ 23. Common Mistakes

### 1. Calling instead of passing

```python
def task():
    return "done"


# Wrong:   run_later(task())
# Correct: run_later(task)
def run_later(function):
    return function()


print(run_later(task))
```

Output:

```text
done
```

### 2. Reusing an exhausted iterator

```python
evens = filter(lambda n: n % 2 == 0, range(6))

print(sum(evens))
print(sum(evens))
```

Output:

```text
6
0
```

### 3. Using `map()` only for side effects

```python
# Nothing is printed: map() is lazy and nobody consumes it.
map(print, [1, 2, 3])

# Use a normal loop for side effects.
for number in [1, 2, 3]:
    print(number, end=" ")
```

Output:

```text
1 2 3
```

### 4. Writing clever one-liners

If a line contains two lambdas or three nested calls, give the steps names.

### 5. Forcing recursion

Python has a recursion limit and does not optimize tail calls. A loop is normally the right choice for long sequences.

---

# 🌍 24. Real-Life Project Applications

```text
Backend
→ Validation rules, middleware, dispatch tables

Data engineering
→ Transform steps, map/filter/reduce on clusters

AI / ML
→ Preprocessing pipelines and loss functions passed as arguments

Automation
→ Small reusable file and text transformations

Testing
→ Pure functions that need no mocks

Event systems
→ Callbacks and handlers stored by event name
```

---

# 🎤 25. Interview Perspective

### What does "functions are first-class" mean?

Functions are objects. They can be assigned to names, stored in containers, passed as arguments, and returned from other functions.

### What is a pure function?

A function that returns the same result for the same arguments and has no side effects.

### `map()` vs list comprehension?

Both transform items. `map()` is lazy and reads well with an existing function. A comprehension builds a list immediately and reads better with an expression or a condition.

### Why was `reduce()` moved to `functools`?

Most uses are clearer as a loop, or as `sum()`, `max()`, `any()`, or `all()`. It remains available for general reductions.

### What is a closure?

A function together with the variables it remembers from its enclosing scope.

### Closure vs `partial`?

A closure can contain any logic and looks variables up when it runs. `partial` only pre-fills arguments and stores their values immediately.

### Is Python a functional language?

It is multi-paradigm. It supports functional style but does not enforce purity or immutability, and it does not optimize tail calls.

---

# 🧪 26. Final Self-Test — 35 Questions

> **Rule:** Close the notes and answer from memory.

```text
1. What is functional programming?

2. How does it differ from imperative programming?

3. What does "first-class function" mean?

4. What is the difference between greet and greet()?

5. What is a higher-order function?

6. Name three built-in functions that accept another function.

7. What two conditions make a function pure?

8. Why are pure functions easy to test?

9. Why can a pure function be cached safely?

10. What is a side effect? Give four examples.

11. Why is reading date.today() inside logic a hidden input?

12. What does immutability mean?

13. What does dataclasses.replace() return?

14. When is copying instead of mutating too expensive?

15. Why can a function that mutates a local list still be pure?

16. What can a lambda not contain?

17. When should you use def instead of lambda?

18. What type does map() return?

19. Why is the second list(map_object) empty?

20. What happens when map() receives iterables of different lengths?

21. What does filter(None, items) do, and what is its danger?

22. How does reduce() work step by step?

23. Why should reduce() receive an initial value?

24. Which built-ins replace common uses of reduce()?

25. What is short-circuiting in any() and all()?

26. Why does all([]) return True?

27. When is a comprehension better than map()?

28. What is a closure?

29. What does nonlocal do?

30. When would you choose a class instead of a closure?

31. What does functools.partial do?

32. How does partial avoid the late-binding trap?

33. What is function composition?

34. What is a dispatch table, and what does it replace?

35. What is "functional core, imperative shell"?
```

---

# 🏋️ 27. Practice Problems

Solve these before reading the solutions.

```text
1. Write compose(*functions) that returns a new function applying
   the functions from right to left.

2. Using one expression, get the total length of all words that
   start with a vowel.

3. Write count_calls() that returns two functions: one that
   increments a private counter and one that reads it.

4. Group a list of words by their length into a dictionary.

5. Rewrite this without mutation of the argument:
   def clean(d): d.pop("password", None); return d
```

### Solutions

```python
from functools import reduce


# 1. Right-to-left composition.
def compose(*functions):
    return lambda value: reduce(lambda acc, f: f(acc), reversed(functions), value)


add_one_then_double = compose(lambda x: x * 2, lambda x: x + 1)
print(add_one_then_double(5))


# 2. Filter and transform inside sum().
words = ["apple", "sky", "orange"]
print(sum(len(word) for word in words if word[0] in "aeiou"))


# 3. Two closures sharing the same private variable.
def count_calls():
    count = 0

    def increment():
        nonlocal count
        count += 1

    def read():
        return count

    return increment, read


increment, read = count_calls()
increment()
increment()
print(read())


# 4. Grouping.
def group_by_length(items):
    groups = {}
    for item in items:
        groups.setdefault(len(item), []).append(item)
    return groups


print(group_by_length(["a", "bb", "c", "dd"]))


# 5. Return a new dictionary.
def clean(data):
    return {key: value for key, value in data.items() if key != "password"}


user = {"name": "Alice", "password": "x"}
print(clean(user), "password" in user)
```

Output:

```text
12
11
2
{1: ['a', 'c'], 2: ['bb', 'dd']}
{'name': 'Alice'} True
```

---

# ⚡ 28. Quick Revision

```text
FIRST-CLASS
→ Functions are values

HIGHER-ORDER
→ Takes or returns a function

PURE
→ Same input, same output, no side effects

SIDE EFFECT
→ A change outside the return value

IMMUTABILITY
→ Create a new value instead of changing

LAMBDA
→ One-expression anonymous function

MAP
→ Transform every item, lazily

FILTER
→ Keep matching items, lazily

REDUCE
→ Combine items into one value

CLOSURE
→ Function + remembered variables

PARTIAL
→ Pre-fill arguments

COMPOSITION
→ Output of one is input of the next

DISPATCH TABLE
→ Dictionary of functions
```

---

# 🧠 29. Final Mental Model

```text
            Data
              │
              ↓
   ┌─────────────────────┐
   │   Pure functions    │
   │ map · filter · sort │
   │  compose · reduce   │
   └──────────┬──────────┘
              ↓
          New data
              │
              ↓
     One place for effects
   (print · save · send · log)
```

---

# ✅ 30. Chapter Completion Checklist

```text
FOUNDATION
☐ I understand first-class functions.
☐ I can write a higher-order function.
☐ I know the difference between passing and calling.

PREDICTABILITY
☐ Pure functions
☐ Side effects
☐ Hidden inputs
☐ Immutability

TOOLS
☐ lambda
☐ map()
☐ filter()
☐ reduce()
☐ any() / all()
☐ operator module

BUILDING FUNCTIONS
☐ Closures
☐ nonlocal
☐ functools.partial
☐ Composition
☐ Pipelines

ENGINEERING
☐ Comprehension vs map()
☐ Dispatch tables
☐ Strategy functions
☐ Functional core, imperative shell

REVISION
☐ I solved the practice problems.
☐ I can answer the 35 self-test questions.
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
10. Iterators, Generators & Decorators
```

> **Detailed learning:** `09_Functional_Python.md`
>
> **Next revision:** `09_Revision_Functional_Python.md`
>
> **Next chapter:** `10_Iterators_Generators_Decorators.md`

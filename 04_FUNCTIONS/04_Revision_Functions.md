# 🐍 Python Engineering — 04. Functions — Revision

> **Purpose:** Fast revision of the complete Functions chapter.
>
> Use this file after studying `04_Functions.md`. It keeps the important
> definitions, syntax, behaviour, mental models, common mistakes, and
> interview points in a compact revision format.

------------------------------------------------------------------------

# 📚 Functions at a Glance

``` text
04. Functions
│
├── Function Definition & Calling
├── Parameters & Arguments
├── Positional & Keyword Arguments
├── Default Arguments
├── *args & **kwargs
├── Return Values
├── Multiple Return Values
├── Function Scope & LEGB
├── global & nonlocal
├── Lambda Functions
├── Recursive Functions
├── Function Annotations
└── First-Class & Higher-Order Functions
```

------------------------------------------------------------------------

# 🧠 01. Function

A **function** is a reusable block of code designed to perform a
specific task.

Instead of repeating the same logic throughout a program, we define it
once and call it whenever needed.

``` python
def square(number):
    return number * number


print(square(5))
print(square(8))
```

### Remember

``` text
Function
→ reusable behaviour
→ optional inputs
→ optional output
→ improves organization and reuse
```

------------------------------------------------------------------------

# 🧩 02. Definition vs Calling

Definition:

``` python
def greet():
    print("Hello")
```

This creates/defines the function.

Calling:

``` python
greet()
```

This executes the function body.

``` text
def greet():
→ define

greet()
→ call / execute
```

------------------------------------------------------------------------

# 📥 03. Parameters vs Arguments

Parameter:

``` python
def greet(name):
    ...
```

`name` is the parameter.

Argument:

``` python
greet("Alice")
```

`"Alice"` is the argument.

``` text
Parameter → name in definition
Argument  → actual value supplied in call
```

------------------------------------------------------------------------

# 📍 04. Positional Arguments

Arguments are matched according to their position.

``` python
def introduce(name, age):
    print(name, age)


introduce("Alice", 23)
```

Mapping:

``` text
name → "Alice"
age  → 23
```

### Rule

``` text
1st argument → 1st parameter
2nd argument → 2nd parameter
```

------------------------------------------------------------------------

# 🏷️ 05. Keyword Arguments

Arguments can be supplied using parameter names.

``` python
def introduce(name, age):
    print(name, age)


introduce(age=23, name="Alice")
```

Keyword arguments are useful when readability matters or when a function
has many parameters.

``` text
name="Alice"
age=23
```

------------------------------------------------------------------------

# 🔀 06. Positional + Keyword Arguments

Valid:

``` python
def profile(name, age, city):
    print(name, age, city)


profile("Alice", age=23, city="Chennai")
```

Invalid:

``` python
# profile(name="Alice", 23, city="Chennai")
```

### Rule

``` text
positional
    ↓
keyword
```

A positional argument cannot appear after a keyword argument.

------------------------------------------------------------------------

# ⚙️ 07. Default Arguments

A default argument provides a value that is used when the caller omits
that argument.

``` python
def greet(name, message="Hello"):
    print(f"{message}, {name}!")


greet("Alice")
greet("Bob", "Welcome")
```

``` text
greet("Alice")
→ message = "Hello"

greet("Bob", "Welcome")
→ message = "Welcome"
```

------------------------------------------------------------------------

# ⚠️ 08. Mutable Default Argument Trap

Default argument expressions are evaluated when the function is defined.

Avoid:

``` python
def add_item(item, items=[]):
    items.append(item)
    return items
```

Prefer:

``` python
def add_item(item, items=None):
    if items is None:
        items = []

    items.append(item)
    return items
```

### Remember

``` text
Default mutable object
→ may be reused across calls
```

This is a classic Python interview topic.

------------------------------------------------------------------------

# 📦 09. `*args`

`*args` collects extra positional arguments into a tuple.

``` python
def show_args(*args):
    print(args)


show_args(10, 20, 30)
```

Conceptually:

``` text
args = (10, 20, 30)
```

Example:

``` python
def add_all(*args):
    return sum(args)


print(add_all(10, 20, 30))
```

Output:

``` text
60
```

### Remember

``` text
*args
→ extra positional arguments
→ tuple
```

------------------------------------------------------------------------

# 📦 10. `**kwargs`

`**kwargs` collects extra keyword arguments into a dictionary.

``` python
def show_profile(**kwargs):
    print(kwargs)


show_profile(
    name="Alice",
    age=23,
    role="Developer"
)
```

Conceptually:

``` text
kwargs = {
    "name": "Alice",
    "age": 23,
    "role": "Developer"
}
```

### Remember

``` text
**kwargs
→ extra keyword arguments
→ dictionary
```

------------------------------------------------------------------------

# 🧩 11. `*args` + `**kwargs`

Example:

``` python
def example(name, age=18, *args, **kwargs):
    print(name)
    print(age)
    print(args)
    print(kwargs)
```

Conceptually:

``` text
name
→ normal parameter

age
→ default parameter

args
→ extra positional arguments

kwargs
→ extra keyword arguments
```

------------------------------------------------------------------------

# 📤 12. `return`

`return` sends a result back to the caller and immediately ends the
current function execution.

``` python
def add(a, b):
    return a + b


result = add(10, 20)

print(result)
```

Output:

``` text
30
```

### Important

``` text
return
→ send value
+
→ exit current function
```

------------------------------------------------------------------------

# 🚫 13. No Explicit `return`

If a function finishes without returning a value, Python returns `None`.

``` python
def greet():
    print("Hello")


result = greet()

print(result)
```

Output:

``` text
Hello
None
```

Do not confuse `None` with:

``` text
0
False
""
```

------------------------------------------------------------------------

# 🔢 14. Multiple Return Values

Python can return multiple values using tuple packing.

``` python
def calculate(a, b):
    return a + b, a - b, a * b
```

The result is:

``` python
(15, 5, 50)
```

Unpacking:

``` python
addition, subtraction, multiplication = calculate(10, 5)
```

### Remember

``` python
return x, y, z
```

is effectively:

``` python
return (x, y, z)
```

------------------------------------------------------------------------

# 🧭 15. Function Scope

**Scope** determines where a name can be accessed.

``` python
def greet():
    message = "Hello"
    print(message)
```

`message` is local to `greet()`.

``` text
Global / Module Scope
│
└── greet()
      └── message
```

A local variable is not automatically available outside its function.

------------------------------------------------------------------------

# 🧠 16. LEGB

Python's main name-resolution order is:

``` text
L → Local
E → Enclosing
G → Global
B → Built-in
```

Mental model:

``` text
Local
  ↓
Enclosing
  ↓
Global
  ↓
Built-in
```

Python searches from the nearest relevant scope outward.

------------------------------------------------------------------------

# 🌍 17. Global Variables

A module-level variable belongs to the global/module scope.

``` python
message = "Hello"


def greet():
    print(message)


greet()
```

A function can read a global name if it is not shadowed by a closer
binding.

### Engineering Tip

Avoid excessive global mutable state. Explicit function inputs and
outputs are generally easier to test and maintain.

------------------------------------------------------------------------

# 🌍 18. `global`

`global` tells Python that assignments to a name inside a function
should target the module-level binding.

``` python
count = 0


def increment():
    global count
    count += 1


increment()

print(count)
```

Output:

``` text
1
```

### Remember

``` text
global
→ module/global binding
```

Use it carefully.

Without `global`, `count += 1` inside the function raises
`UnboundLocalError`, because assignment makes `count` local.

------------------------------------------------------------------------

# 🔗 19. `nonlocal`

`nonlocal` allows a nested function to rebind a variable from an
enclosing function scope.

``` python
def counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment
```

Then:

``` python
next_count = counter()

print(next_count())
print(next_count())
```

Output:

``` text
1
2
```

### Important Difference

``` text
global
→ global/module scope

nonlocal
→ enclosing function scope
```

------------------------------------------------------------------------

# ⚡ 20. Lambda Functions

A lambda is a compact anonymous function expression.

Syntax:

``` python
lambda parameters: expression
```

Example:

``` python
square = lambda x: x * x

print(square(5))
```

Output:

``` text
25
```

Equivalent:

``` python
def square(x):
    return x * x
```

### Remember

``` text
lambda
→ small function
→ one expression
→ expression result is returned
```

------------------------------------------------------------------------

# 🔃 21. Lambda with `sorted()`

``` python
students = [
    ("Alice", 85),
    ("Bob", 92),
    ("Charlie", 78)
]

students_sorted = sorted(
    students,
    key=lambda student: student[1]
)
```

The lambda tells `sorted()` which value to use as the sorting key.

------------------------------------------------------------------------

# 🔁 22. Recursive Functions

A recursive function calls itself to solve smaller instances of the same
problem.

A correct recursive design normally needs:

``` text
Base case
+
Recursive case
```

Example:

``` python
def countdown(n):
    if n == 0:
        return

    print(n)
    countdown(n - 1)
```

### Mental Model

``` text
countdown(5)
→ countdown(4)
→ countdown(3)
→ countdown(2)
→ countdown(1)
→ countdown(0)
→ stop
```

------------------------------------------------------------------------

# 🧮 23. Recursive Factorial

``` python
def factorial(n):
    if n == 0:
        return 1

    return n * factorial(n - 1)


print(factorial(5))
```

Output:

``` text
120
```

Core idea:

``` text
5!
→ 5 × 4 × 3 × 2 × 1
→ 120
```

------------------------------------------------------------------------

# ⚠️ 24. Recursion Depth

Python limits recursion depth.

A recursive function without a reachable base case can eventually raise:

``` text
RecursionError
```

Bad:

``` python
def infinite():
    infinite()
```

### Remember

``` text
Recursion
→ needs a reachable stopping condition
```

Iteration is often preferable in Python when recursion does not provide
a clear structural advantage.

------------------------------------------------------------------------

# 🏷️ 25. Function Annotations

Annotations document expected parameter and return types.

``` python
def add(a: int, b: int) -> int:
    return a + b
```

Meaning:

``` text
a: int
→ expected type information for a

b: int
→ expected type information for b

-> int
→ expected return type information
```

------------------------------------------------------------------------

# ⚠️ 26. Type Hints ≠ Automatic Runtime Validation

This:

``` python
def add(a: int, b: int) -> int:
    ...
```

does not automatically make Python reject every non-`int` argument.

Annotations mainly support:

``` text
Documentation
IDE assistance
Static analysis
Type checking
Developer communication
```

Runtime validation requires explicit checks or external tooling.

------------------------------------------------------------------------

# 🧱 27. First-Class Functions

Python functions are **first-class objects**.

They can be:

``` text
Assigned to variables
Stored in collections
Passed as arguments
Returned from functions
```

Example:

``` python
def greet():
    return "Hello"


message_function = greet

print(message_function())
```

`greet` and `message_function` refer to the same function object.

------------------------------------------------------------------------

# 📥 28. Passing Functions as Arguments

``` python
def square(x):
    return x * x


def apply_function(function, value):
    return function(value)


print(apply_function(square, 5))
```

Output:

``` text
25
```

The function itself is passed as an argument.

------------------------------------------------------------------------

# 🔝 29. Higher-Order Functions

A higher-order function either:

``` text
accepts a function
OR
returns a function
OR
does both
```

Example:

``` python
def apply_twice(function, value):
    return function(function(value))


def double(x):
    return x * 2


print(apply_twice(double, 5))
```

Output:

``` text
20
```

------------------------------------------------------------------------

# 🔒 30. Closures

A closure is a function that retains access to variables from an
enclosing scope even after the enclosing function has returned.

``` python
def multiplier(factor):

    def multiply(number):
        return number * factor

    return multiply


double = multiplier(2)

print(double(10))
```

Output:

``` text
20
```

### Mental Model

``` text
multiplier(2)
      ↓
factor = 2
      ↓
returns multiply()
      ↓
multiply() remembers factor
```

Closures are an important foundation for decorators.

### Late binding trap

``` python
print([f() for f in [lambda: i for i in range(3)]])      # [2, 2, 2]
print([f() for f in [lambda i=i: i for i in range(3)]])  # [0, 1, 2]
```

A closure remembers the **variable**, not its old value.

------------------------------------------------------------------------

# 📤 31. Argument Unpacking

`*` can unpack an iterable into positional arguments.

``` python
def add(a, b, c):
    return a + b + c


numbers = [10, 20, 30]

print(add(*numbers))
```

Conceptually:

``` python
add(*numbers)
```

becomes:

``` python
add(10, 20, 30)
```

`**` can unpack a mapping into keyword arguments:

``` python
def profile(name, age):
    print(name, age)


data = {
    "name": "Alice",
    "age": 23
}

profile(**data)
```

------------------------------------------------------------------------

# 🧭 32. Positional-Only Parameters

`/` makes parameters before it positional-only.

``` python
def divide(a, b, /):
    return a / b
```

Valid:

``` python
divide(10, 2)
```

Invalid:

``` python
# divide(a=10, b=2)
```

### Remember

``` text
/
→ positional-only separator
```

------------------------------------------------------------------------

# 🏷️ 33. Keyword-Only Parameters

`*` in a function signature can make following parameters keyword-only.

``` python
def create_user(name, *, age, city):
    print(name, age, city)
```

Valid:

``` python
create_user(
    "Alice",
    age=23,
    city="Chennai"
)
```

Invalid:

``` python
# create_user("Alice", 23, "Chennai")
```

### Remember

``` text
*
→ keyword-only separator
```

------------------------------------------------------------------------

# 🧠 34. Function Signature

A signature describes how a function accepts arguments.

Example:

``` python
def process(
    name,
    age=18,
    *args,
    city="Unknown",
    **kwargs
):
    ...
```

Quick interpretation:

``` text
name
→ required

age
→ default value

*args
→ extra positional arguments

city
→ keyword-oriented optional parameter

**kwargs
→ extra keyword arguments
```

------------------------------------------------------------------------

# 🔄 35. `*args` vs `*` in a Signature

These are related but different uses of `*`.

``` python
def example(*args):
    ...
```

Here `*args` collects extra positional arguments.

But:

``` python
def example(name, *, age):
    ...
```

Here `*` separates positional parameters from keyword-only parameters.

### Remember

``` text
*args
→ collect

*
→ enforce keyword-only parameters
```

------------------------------------------------------------------------

# 🔄 36. `**kwargs` vs `**` Unpacking

These are also different contexts.

``` python
def show(**kwargs):
    ...
```

`**kwargs` collects keyword arguments.

But:

``` python
data = {"name": "Alice", "age": 23}

show(**data)
```

`**data` unpacks a mapping into keyword arguments.

### Remember

``` text
**kwargs
→ collect

**mapping
→ unpack
```

------------------------------------------------------------------------

# 🚨 37. Common Mistakes

### Forgetting `()`

``` python
greet
```

refers to the function.

``` python
greet()
```

calls it.

------------------------------------------------------------------------

### Confusing `print()` with `return`

``` python
def add(a, b):
    print(a + b)
```

prints the result but does not return it.

Use:

``` python
def add(a, b):
    return a + b
```

when the caller needs the result.

------------------------------------------------------------------------

### Mutable default argument

Avoid:

``` python
def add_item(item, items=[]):
    ...
```

Prefer:

``` python
def add_item(item, items=None):
    if items is None:
        items = []
```

------------------------------------------------------------------------

### Overusing `global`

Global mutable state can make code difficult to test and reason about.

Prefer:

``` python
def calculate(price, tax):
    return price + tax
```

------------------------------------------------------------------------

### Missing recursion base case

Every recursive path must eventually reach a stopping condition.

------------------------------------------------------------------------

### Assuming annotations enforce types

They do not automatically provide runtime validation.

------------------------------------------------------------------------

### Wrong argument order

``` python
def profile(name, age):
    ...
```

This is syntactically valid but logically wrong:

``` python
profile(23, "Alice")
```

------------------------------------------------------------------------

# 🎤 38. Interview Quick Fire

``` text
Q: What is a function?
A: A reusable block of code that performs a specific task.

Q: Parameter vs argument?
A: Parameter is the name in the definition; argument is the value supplied during the call.

Q: What is *args?
A: Extra positional arguments collected into a tuple.

Q: What is **kwargs?
A: Extra keyword arguments collected into a dictionary.

Q: What does return do?
A: Sends a value to the caller and exits the current function.

Q: What happens without an explicit return?
A: The function returns None.

Q: What is LEGB?
A: Local, Enclosing, Global, Built-in.

Q: What does global do?
A: Allows a function to rebind a module-level global name.

Q: What does nonlocal do?
A: Allows a nested function to rebind an enclosing-function variable.

Q: What is lambda?
A: A compact anonymous function expression.

Q: What is recursion?
A: A function calling itself to solve smaller instances of a problem.

Q: What is a closure?
A: A function that retains access to variables from an enclosing scope.

Q: What are first-class functions?
A: Functions treated as objects that can be assigned, passed, stored, and returned.

Q: What is a higher-order function?
A: A function that accepts or returns another function.

Q: Do annotations enforce types automatically?
A: No.

Q: What does / mean in a function signature?
A: Parameters before it are positional-only.

Q: What does * mean in a function signature?
A: Parameters after it are keyword-only.
```

------------------------------------------------------------------------

# 📊 39. Quick Reference Table

| Concept | Quick Recall |
|---|---|
| `def` | Define function |
| `function()` | Call function |
| Parameter | Name in definition |
| Argument | Value in call |
| Positional | Matched by position |
| Keyword | Matched by name |
| Default | Used when omitted |
| `*args` | Extra positional → tuple |
| `**kwargs` | Extra keyword → dict |
| `return` | Result + exit |
| No return | `None` |
| LEGB | Local → Enclosing → Global → Built-in |
| `global` | Rebind global name |
| `nonlocal` | Rebind enclosing name |
| `lambda` | Compact anonymous function |
| Recursion | Function calls itself |
| Annotation | Type/documentation information |
| First-class | Function treated as object |
| Higher-order | Accepts/returns functions |
| Closure | Retains enclosing state |
| `/` | Positional-only |
| `*` | Keyword-only separator |
| `*iterable` | Positional unpacking |
| `**mapping` | Keyword unpacking |

------------------------------------------------------------------------

# ⚡ 40. One-Minute Revision Map

``` text
FUNCTION
│
├── def
│   └── define
│
├── ()
│   └── call
│
├── parameters
│   └── expected inputs
│
├── arguments
│   └── supplied values
│
└── return
    └── result + exit


ARGUMENTS
│
├── positional
├── keyword
├── default
├── *args
└── **kwargs


SCOPE
│
└── LEGB
    ├── Local
    ├── Enclosing
    ├── Global
    └── Built-in

global
→ global/module binding

nonlocal
→ enclosing-function binding


FUNCTIONAL PYTHON
│
├── lambda
├── first-class functions
├── higher-order functions
└── closures


RECURSION
│
├── base case
└── recursive case


API DESIGN
│
├── positional-only → /
└── keyword-only → *
```

------------------------------------------------------------------------

# ✅ 41. Revision Checklist

``` text
FUNCTION BASICS
☐ Define functions
☐ Call functions
☐ Understand definition vs calling
☐ Understand parameters
☐ Understand arguments
☐ Return values
☐ Understand None return behaviour

ARGUMENTS
☐ Positional arguments
☐ Keyword arguments
☐ Positional + keyword ordering
☐ Default arguments
☐ Mutable default argument behaviour
☐ *args
☐ **kwargs
☐ Positional unpacking
☐ Keyword unpacking

SCOPE
☐ Local scope
☐ Enclosing scope
☐ Global scope
☐ Built-in scope
☐ LEGB
☐ global
☐ nonlocal

FUNCTIONAL CONCEPTS
☐ Lambda
☐ First-class functions
☐ Passing functions as arguments
☐ Returning functions
☐ Higher-order functions
☐ Closures

RECURSION
☐ Base case
☐ Recursive case
☐ Recursive factorial
☐ Recursion depth
☐ Know when iteration is preferable

TYPE INFORMATION
☐ Parameter annotations
☐ Return annotations
☐ Understand annotation limitations

FUNCTION API DESIGN
☐ Function signatures
☐ Positional-only parameters
☐ Keyword-only parameters
```

------------------------------------------------------------------------

# 🎯 42. Final Recall

``` text
FUNCTION
→ reusable unit of behaviour

PARAMETER
→ input name in definition

ARGUMENT
→ actual value in call

*args
→ extra positional arguments

**kwargs
→ extra keyword arguments

return
→ send result + exit

None
→ default result when no explicit return

LEGB
→ Local → Enclosing → Global → Built-in

global
→ rebind module-level name

nonlocal
→ rebind enclosing-function name

lambda
→ compact anonymous function

recursion
→ function calls itself

annotation
→ type/documentation information

first-class function
→ function treated as an object

higher-order function
→ accepts/returns functions

closure
→ retains enclosing-scope access

/
→ positional-only

*
→ keyword-only separator
```

------------------------------------------------------------------------

# 🏁 Chapter Completion

``` text
01. Python Foundation
        ↓
02. Core Python
        ↓
03. Python Data Structures
        ↓
03. Revision — Data Structures
        ↓
04. Functions
        ↓
04. Revision — Functions
        ↓
05. Object-Oriented Programming
```

> **Detailed learning:** `04_Functions.md`
>
> **Fast revision:** `04_Revision_Functions.md`
>
> **Next:** `05_OOP.md`

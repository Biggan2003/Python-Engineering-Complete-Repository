# 🐍 Python Engineering — 04. Functions

> **Goal:** Understand Python functions deeply enough to write reusable,
> readable, maintainable code and to reason about parameters, arguments,
> scope, return values, recursion, annotations, and higher-order
> functions.

------------------------------------------------------------------------

# 📚 Chapter Overview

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

# 🧠 01. What Is a Function?

A **function** is a reusable block of code that performs a specific
task. Instead of writing the same logic repeatedly, we define that logic
once and call the function whenever we need it.

For example, without a function:

``` python
number = 5
result = number * number
print(result)

number = 8
result = number * number
print(result)
```

The same calculation is repeated. A function gives that logic a reusable
name:

``` python
def square(number):
    return number * number


print(square(5))
print(square(8))
```

### Why Functions Matter

Functions help us:

-   **Reuse code** instead of duplicating it.
-   **Organize programs** into smaller logical units.
-   **Improve readability** by giving behaviour a meaningful name.
-   **Make maintenance easier** because one implementation can be
    changed in one place.
-   **Make testing easier** because individual pieces of behaviour can
    be tested independently.

### Mental Model

``` text
Define
  ↓
Provide inputs
  ↓
Execute logic
  ↓
Produce output
  ↓
Return to caller
```

A professional Python program is usually built from many small pieces of
behaviour rather than one huge block of code.

------------------------------------------------------------------------

# 🧩 02. Function Definition

A function is defined with the `def` keyword.

### Basic Structure

``` python
def function_name():
    # function body
    statement
```

Example:

``` python
def greet():
    print("Hello, Python!")
```

Defining the function does **not** execute its body immediately.

To execute it, call it:

``` python
greet()
```

Output:

``` text
Hello, Python!
```

### Definition vs Call

``` python
def greet():
    print("Hello")
```

means:

> Define a function and bind the function object to the name `greet`.

``` python
greet()
```

means:

> Call the function and execute its body.

This distinction is fundamental to understanding Python functions.

------------------------------------------------------------------------

# ▶️ 03. Function Calling

A function is normally called by writing its name followed by
parentheses.

``` python
def say_hello():
    print("Hello!")


say_hello()
say_hello()
say_hello()
```

Output:

``` text
Hello!
Hello!
Hello!
```

The same function can therefore be executed many times.

### Function Call Flow

``` text
say_hello()
    ↓
Find function object
    ↓
Bind arguments if present
    ↓
Execute function body
    ↓
Return result/control
```

------------------------------------------------------------------------

# 📥 04. Parameters & Arguments

These terms are closely related but mean different things.

A **parameter** is a name written in the function definition that
represents an expected input.

``` python
def greet(name):
    print(f"Hello, {name}!")
```

Here:

``` text
name → parameter
```

An **argument** is the actual value supplied during a function call.

``` python
greet("Alice")
```

Here:

``` text
"Alice" → argument
```

### Mental Model

``` text
Definition:
def greet(name):
           ↑
       parameter

Call:
greet("Alice")
       ↑
     argument
```

Think of a parameter as a labelled input slot and an argument as the
value placed into that slot.

------------------------------------------------------------------------

# 🔢 05. Multiple Parameters

A function can accept multiple parameters.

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

The arguments are bound to the parameters:

``` text
a → 10
b → 20
```

------------------------------------------------------------------------

# 📍 06. Positional Arguments

A positional argument is matched to a parameter based on its position.

``` python
def introduce(name, age):
    print(f"My name is {name} and I am {age} years old.")


introduce("Alice", 23)
```

Output:

``` text
My name is Alice and I am 23 years old.
```

Mapping:

``` text
1st argument → 1st parameter
2nd argument → 2nd parameter
```

Positional arguments are concise, but the caller needs to understand the
parameter order.

------------------------------------------------------------------------

# 🏷️ 07. Keyword Arguments

A keyword argument explicitly names the parameter.

``` python
def introduce(name, age):
    print(f"My name is {name} and I am {age} years old.")


introduce(age=23, name="Alice")
```

The order can differ because Python matches the values by parameter
name.

Another example:

``` python
introduce(name="Alice", age=23)
```

Keyword arguments can make calls more readable, especially when a
function has several parameters.

------------------------------------------------------------------------

# 🔀 08. Positional + Keyword Arguments

Python allows positional and keyword arguments in the same call, but
positional arguments must come first.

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
positional arguments
        ↓
keyword arguments
```

Do not place a positional argument after a keyword argument.

------------------------------------------------------------------------

# ⚙️ 09. Default Arguments

A default argument gives a parameter a value that is used when the
caller does not provide one.

``` python
def greet(name, message="Hello"):
    print(f"{message}, {name}!")


greet("Alice")
greet("Bob", "Welcome")
```

Output:

``` text
Hello, Alice!
Welcome, Bob!
```

First call:

``` text
name = "Alice"
message = "Hello"
```

Second call:

``` text
name = "Bob"
message = "Welcome"
```

Default parameters are useful when a function has a common or
conventional value that callers should not have to specify every time.

------------------------------------------------------------------------

# ⚠️ 10. Mutable Default Argument Trap

Default argument expressions are evaluated when the function is defined,
not freshly each time the function is called.

This can cause an unexpected shared mutable object:

``` python
def add_item(item, items=[]):
    items.append(item)
    return items
```

The same default list can be reused across calls.

A safer pattern is:

``` python
def add_item(item, items=None):
    if items is None:
        items = []

    items.append(item)
    return items
```

### Mental Model

``` text
Function definition
      ↓
Default object created
      ↓
Calls can reuse that object
```

This is one of the most important Python-specific function behaviours to
remember.

### See it happen

``` python
def add_item(item, items=[]):
    items.append(item)
    return items


print(add_item("a"))
print(add_item("b"))
```

Output:

``` text
['a']
['a', 'b']
```

The second call was expected to return `['b']`, but both calls used the
same default list.

------------------------------------------------------------------------

# 📦 11. `*args`

`*args` allows a function to accept an arbitrary number of positional
arguments.

``` python
def add_all(*args):
    return sum(args)


print(add_all(10, 20))
print(add_all(10, 20, 30, 40))
```

Output:

``` text
30
100
```

Inside the function, `args` is a tuple:

``` python
def show_args(*args):
    print(args)
    print(type(args))


show_args(1, 2, 3)
```

Conceptually:

``` text
args = (1, 2, 3)
```

The name `args` is conventional. The `*` is what enables the packing
behaviour.

------------------------------------------------------------------------

# 📦 12. `**kwargs`

`**kwargs` allows a function to accept an arbitrary number of keyword
arguments.

``` python
def show_profile(**kwargs):
    print(kwargs)


show_profile(
    name="Alice",
    age=23,
    role="Developer"
)
```

Output conceptually:

``` text
{'name': 'Alice', 'age': 23, 'role': 'Developer'}
```

Inside the function, `kwargs` is a dictionary.

``` text
keyword arguments
       ↓
     **kwargs
       ↓
   dictionary
```

The name `kwargs` is conventional; in a function definition, `**` provides
the packing behaviour. In a call, `**` does the opposite and unpacks a
mapping.

------------------------------------------------------------------------

# 🧩 13. Combining Parameters, `*args`, and `**kwargs`

A function can combine several parameter styles.

``` python
def example(name, age=18, *args, **kwargs):
    print(name)
    print(age)
    print(args)
    print(kwargs)


example(
    "Alice",
    23,
    "Python",
    "Engineering",
    city="Chennai",
    role="Developer"
)
```

Conceptually:

``` text
name   → "Alice"
age    → 23
args   → ("Python", "Engineering")
kwargs → {"city": "Chennai", "role": "Developer"}
```

This is useful when designing flexible APIs, although explicit
parameters are usually preferable when the expected inputs are known.

------------------------------------------------------------------------

# 📤 14. Return Values

The `return` statement sends a result from a function back to its
caller.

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

`return` has two important effects:

1.  It provides a value to the caller.
2.  It immediately stops execution of the current function.

Example:

``` python
def test():
    print("Before")
    return 100
    print("After")


print(test())
```

Output:

``` text
Before
100
```

`"After"` is never printed.

------------------------------------------------------------------------

# 🚫 15. Function Without `return`

If a function finishes without an explicit return value, Python returns
`None`.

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

Do not confuse:

``` text
None
```

with:

``` text
0
False
""
```

They are different values.

------------------------------------------------------------------------

# 🔢 16. Multiple Return Values

Python allows a function to return multiple values.

``` python
def calculate(a, b):
    return a + b, a - b, a * b


result = calculate(10, 5)

print(result)
```

Output:

``` text
(15, 5, 50)
```

The returned result is a tuple.

You can unpack it:

``` python
addition, subtraction, multiplication = calculate(10, 5)

print(addition)
print(subtraction)
print(multiplication)
```

### Mental Model

``` python
return x, y, z
```

is effectively returning:

``` python
return (x, y, z)
```

------------------------------------------------------------------------

# 🧭 17. Function Scope

**Scope** describes where a name can be accessed.

``` python
def greet():
    message = "Hello"
    print(message)


greet()

# print(message)
```

`message` is a local name belonging to the function's scope.

It is not automatically available in the surrounding module scope.

### Mental Model

``` text
Module / Global Scope
│
├── greet
│
└── Function Scope
      └── message
```

Understanding scope prevents many confusing bugs involving variables.

------------------------------------------------------------------------

# 📍 18. Local Variables

A variable assigned inside a function is normally local to that
function.

``` python
def calculate():
    result = 100
    print(result)


calculate()
```

Different functions can therefore have local variables with the same
name:

``` python
def first():
    value = 10
    print(value)


def second():
    value = 20
    print(value)
```

The two `value` names belong to different local scopes.

------------------------------------------------------------------------

# 🌍 19. Global Variables

A variable defined at module level is in the module/global scope.

``` python
message = "Hello"


def greet():
    print(message)


greet()
```

The function can read the global name because Python's name-resolution
process searches beyond the local scope when necessary.

However, excessive global mutable state makes code harder to understand,
test, and maintain.

Prefer explicit inputs and outputs when practical.

------------------------------------------------------------------------

# 🧠 20. LEGB Rule

Python's main name-resolution order is remembered as **LEGB**:

``` text
L → Local
E → Enclosing
G → Global
B → Built-in
```

Conceptually:

``` text
Name lookup
    ↓
Local
    ↓
Enclosing function
    ↓
Global / module
    ↓
Built-in
```

Example:

``` python
name = "Global"


def outer():
    name = "Enclosing"

    def inner():
        name = "Local"
        print(name)

    inner()


outer()
```

Output:

``` text
Local
```

Python finds the nearest matching binding first.

------------------------------------------------------------------------

# 🌍 21. `global`

The `global` keyword tells Python that assignments to a particular name
inside the function should target the module-level global binding.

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

Without `global`, the assignment makes `count` a **local** name for the
whole function body. `count += 1` then tries to read that local name
before it has a value:

``` python
count = 0


def increment():
    count += 1


# increment()   # UnboundLocalError
```

### Engineering Tip

Use `global` sparingly. Passing values into functions and returning
results generally creates cleaner and more testable designs.

------------------------------------------------------------------------

# 🔗 22. `nonlocal`

`nonlocal` is used in a nested function when you want to rebind a
variable belonging to an enclosing function scope.

``` python
def counter():
    count = 0

    def increment():
        nonlocal count
        count += 1
        return count

    return increment


next_count = counter()

print(next_count())
print(next_count())
print(next_count())
```

Output:

``` text
1
2
3
```

### Important Difference

``` text
global
→ module/global scope

nonlocal
→ enclosing function scope
```

`nonlocal` does not refer to the global scope.

------------------------------------------------------------------------

# ⚡ 23. Lambda Functions

A **lambda** is a compact anonymous function expression.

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

Equivalent normal function:

``` python
def square(x):
    return x * x
```

A lambda is limited to a single expression.

It is most useful when a small function is needed temporarily,
especially with functions such as `sorted()`, `map()`, and `filter()`.

### Style note

Assigning a lambda to a name, as in the example above, is fine for
learning. In real code PEP 8 recommends `def` instead, because a `def`
function has a proper name in tracebacks. Keep lambdas for short,
unnamed arguments such as `key=`.

------------------------------------------------------------------------

# 🔃 24. Lambda with `sorted()`

Suppose:

``` python
students = [
    ("Alice", 85),
    ("Bob", 92),
    ("Charlie", 78)
]
```

Sort by marks:

``` python
students_sorted = sorted(
    students,
    key=lambda student: student[1]
)

print(students_sorted)
```

The lambda tells `sorted()` which value should be used as the sorting
key.

------------------------------------------------------------------------

# 🔁 25. Recursive Functions

A **recursive function** is a function that calls itself to solve a
problem by reducing it into smaller instances of the same problem.

A useful recursive design normally has:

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


countdown(5)
```

Output:

``` text
5
4
3
2
1
```

### Mental Model

``` text
countdown(5)
    ↓
countdown(4)
    ↓
countdown(3)
    ↓
countdown(2)
    ↓
countdown(1)
    ↓
countdown(0)
    ↓
stop
```

The base case is what prevents infinite recursion.

------------------------------------------------------------------------

# 🧮 26. Recursive Factorial

Factorial follows:

``` text
n! = n × (n - 1)!
0! = 1
```

Python implementation:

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

Execution conceptually becomes:

``` text
factorial(5)
→ 5 × factorial(4)
→ 5 × 4 × factorial(3)
→ 5 × 4 × 3 × factorial(2)
→ 5 × 4 × 3 × 2 × factorial(1)
→ 5 × 4 × 3 × 2 × 1
→ 120
```

------------------------------------------------------------------------

# ⚠️ 27. Recursion Depth

Python limits recursion depth to protect the interpreter from
uncontrolled call-stack growth.

A recursive function without a reachable base case can eventually raise
`RecursionError`.

``` python
def infinite():
    infinite()
```

Do not use recursion merely because it looks elegant.

For many problems, iteration is clearer and more memory-efficient in
Python.

The limit is configurable, and CPython's default is 1000:

``` python
import sys

print(sys.getrecursionlimit())
```

Note that a base case must also be *reachable*. The `factorial()` above
never reaches `n == 0` for a negative number, so production code should
reject negative input first.

------------------------------------------------------------------------

# 🏷️ 28. Function Annotations

Function annotations allow you to document expected parameter and return
types.

``` python
def add(a: int, b: int) -> int:
    return a + b
```

Here:

``` text
a: int
→ annotation for parameter a

b: int
→ annotation for parameter b

-> int
→ annotation for the return value
```

Annotations improve communication and can be used by IDEs, documentation
systems, and static type-checking tools.

------------------------------------------------------------------------

# ⚠️ 29. Type Hints Are Not Automatic Runtime Validation

Consider:

``` python
def add(a: int, b: int) -> int:
    return a + b
```

The annotations do not automatically make Python enforce those types on
every function call.

Python's normal runtime does not treat the annotations as automatic
validation rules.

Think of them as:

``` text
Type annotations
      ↓
Documentation
      +
IDE support
      +
Static analysis
      +
Developer communication
```

If runtime validation is required, it must be implemented explicitly or
provided by another tool/library.

------------------------------------------------------------------------

# 🧱 30. First-Class Functions

Python functions are **first-class objects**.

This means functions can be:

-   Assigned to variables
-   Stored in collections
-   Passed as arguments
-   Returned from other functions

Example:

``` python
def greet():
    return "Hello"


message_function = greet

print(message_function())
```

Output:

``` text
Hello
```

Both names refer to the same function object.

### Mental Model

``` text
greet ─────────┐
               ↓
        function object
               ↑
message_function
```

------------------------------------------------------------------------

# 📥 31. Passing Functions as Arguments

Because functions are first-class objects, one function can receive
another function as an argument.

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

Here:

``` text
square
  ↓
passed as argument
  ↓
apply_function()
  ↓
function(value)
```

This is the foundation of higher-order programming.

------------------------------------------------------------------------

# 🔝 32. Higher-Order Functions

A **higher-order function** is a function that accepts another function
as an argument, returns a function, or both.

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

Execution:

``` text
double(5)
→ 10

double(10)
→ 20
```

Higher-order functions allow behaviour to be passed around as data.

------------------------------------------------------------------------

# 🔙 33. Returning a Function

A function can return another function.

``` python
def multiplier(factor):

    def multiply(number):
        return number * factor

    return multiply
```

Create specialized functions:

``` python
double = multiplier(2)
triple = multiplier(3)

print(double(10))
print(triple(10))
```

Output:

``` text
20
30
```

The returned function retains access to the enclosing `factor`. This
leads directly to the concept of closures.

------------------------------------------------------------------------

# 🔒 34. Closures

A **closure** is a function that retains access to variables from an
enclosing scope even after the enclosing function has returned.

Example:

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

Although `multiplier()` has already returned, the returned `multiply()`
function can still access `factor`.

### Mental Model

``` text
multiplier(2)
      │
      ├── factor = 2
      │
      └── returns multiply()
                 │
                 └── retains access to factor
```

Closures become especially important when learning decorators and
advanced function patterns.

### ⚠️ Late binding trap

A closure remembers the **variable**, not the value it had when the
function was created.

``` python
functions = [lambda: i for i in range(3)]

print([function() for function in functions])
```

Output:

``` text
[2, 2, 2]
```

By the time the functions run, the loop has finished and `i` is `2`. Bind
the current value with a default argument:

``` python
functions = [lambda i=i: i for i in range(3)]

print([function() for function in functions])
```

Output:

``` text
[0, 1, 2]
```

------------------------------------------------------------------------

# 🧩 35. Argument Unpacking

An iterable can be unpacked into positional arguments using `*`.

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

behaves like:

``` python
add(10, 20, 30)
```

Keyword arguments can be unpacked from a mapping using `**`:

``` python
def profile(name, age):
    print(name, age)


data = {
    "name": "Alice",
    "age": 23
}

profile(**data)
```

Conceptually:

``` python
profile(name="Alice", age=23)
```

------------------------------------------------------------------------

# 🧭 36. Positional-Only Parameters

Python can require parameters to be supplied positionally by placing `/`
in the function signature.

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

Everything before `/` is positional-only.

This can be useful when designing stable and explicit APIs.

------------------------------------------------------------------------

# 🏷️ 37. Keyword-Only Parameters

A `*` in a function signature can make parameters after it keyword-only.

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

### Signature Model

``` python
def function(
    positional_only,
    /,
    positional_or_keyword,
    *,
    keyword_only
):
    ...
```

These tools are useful for creating clear APIs that prevent ambiguous
calls.

------------------------------------------------------------------------

# 🧠 38. Function Signature

A function signature describes how a function accepts arguments.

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

Conceptually:

``` text
name
→ required

age
→ optional default

*args
→ extra positional arguments

city
→ keyword-friendly optional parameter

**kwargs
→ extra keyword arguments
```

Reading signatures accurately is an important professional Python skill.

------------------------------------------------------------------------

# 🧪 39. Practical Example — Reusable Calculator

``` python
def calculate(a, b, operation):
    if operation == "add":
        return a + b

    if operation == "subtract":
        return a - b

    if operation == "multiply":
        return a * b

    if operation == "divide":
        if b == 0:
            raise ValueError("Cannot divide by zero")

        return a / b

    raise ValueError("Unknown operation")


print(calculate(10, 5, "add"))
print(calculate(10, 5, "multiply"))
```

The function has a clear responsibility:

``` text
Receive input
    ↓
Choose operation
    ↓
Perform calculation
    ↓
Return result
```

This separation makes the logic reusable from many different parts of a
program.

------------------------------------------------------------------------

# 🧪 40. Practical Example — Higher-Order Processing

``` python
def apply_operation(numbers, operation):
    results = []

    for number in numbers:
        results.append(operation(number))

    return results


def square(number):
    return number * number


numbers = [1, 2, 3, 4]

print(apply_operation(numbers, square))
```

Output:

``` text
[1, 4, 9, 16]
```

Here, `square` is passed as data.

That demonstrates why Python's first-class function model is powerful.

------------------------------------------------------------------------

# 🚨 41. Common Mistakes

## Mistake 1 — Forgetting the function call

``` python
def greet():
    print("Hello")


greet
```

This only refers to the function object.

To execute it:

``` python
greet()
```

------------------------------------------------------------------------

## Mistake 2 — Confusing `print()` with `return`

``` python
def add(a, b):
    print(a + b)
```

This displays a value but does not return it.

If the caller needs the result:

``` python
def add(a, b):
    return a + b
```

------------------------------------------------------------------------

## Mistake 3 — Mutable default arguments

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

## Mistake 4 — Overusing global state

Global mutable state can make functions harder to test and reason about.

Prefer explicit inputs and outputs:

``` python
def calculate(price, tax):
    return price + tax
```

------------------------------------------------------------------------

## Mistake 5 — Missing recursion base case

A recursive function must have a stopping condition that can actually be
reached.

------------------------------------------------------------------------

## Mistake 6 — Assuming type annotations enforce types

``` python
def add(a: int, b: int) -> int:
    ...
```

The annotation alone does not perform runtime validation.

------------------------------------------------------------------------

## Mistake 7 — Wrong argument order

A call can be syntactically valid but logically wrong:

``` python
def profile(name, age):
    ...


profile(23, "Alice")
```

Meaningful names, documentation, and type hints can reduce this kind of
mistake.

------------------------------------------------------------------------

# 🎤 42. Interview Perspective

### Q1. What is a function?

A reusable block of code that performs a specific task and can accept
inputs and optionally return a result.

### Q2. Parameter vs argument?

``` text
Parameter → name in function definition
Argument  → actual value supplied during a call
```

### Q3. What is `*args`?

It collects extra positional arguments into a tuple.

### Q4. What is `**kwargs`?

It collects extra keyword arguments into a dictionary.

### Q5. What does `return` do?

It sends a value to the caller and immediately terminates the current
function execution.

### Q6. What does a function return without an explicit return?

`None`.

### Q7. What is LEGB?

``` text
Local
Enclosing
Global
Built-in
```

It describes the main order used for name resolution.

### Q8. What does `global` do?

It allows a function to rebind a module-level global name.

### Q9. What does `nonlocal` do?

It allows a nested function to rebind a variable from an enclosing
function scope.

### Q10. What is a lambda?

A compact anonymous function expression containing a single expression.

### Q11. What is recursion?

A function calling itself to solve smaller instances of the same
problem.

### Q12. What is a closure?

A function that retains access to variables from an enclosing scope.

### Q13. What are first-class functions?

Functions treated as objects that can be assigned, stored, passed, and
returned.

### Q14. What is a higher-order function?

A function that accepts another function, returns a function, or both.

### Q15. Do annotations enforce types at runtime?

No. Normal Python execution does not automatically enforce function
annotations.

### Q16. What is the mutable default argument problem?

Default expressions are evaluated when the function is defined, so a
mutable default object can be reused across calls.

### Q17. What does `/` mean in a function signature?

Parameters before `/` are positional-only.

### Q18. What does `*` mean in a function signature?

Parameters after `*` are keyword-only.

------------------------------------------------------------------------

# 📊 43. Quick Reference Table

| Concept | Quick Recall |
|---|---|
| `def` | Define a function |
| `function()` | Call a function |
| Parameter | Name in definition |
| Argument | Value in call |
| Positional argument | Matched by position |
| Keyword argument | Matched by name |
| Default argument | Used when omitted |
| `*args` | Extra positional arguments → tuple |
| `**kwargs` | Extra keyword arguments → dict |
| `return` | Send result + exit |
| No explicit return | `None` |
| `global` | Rebind module-level name |
| `nonlocal` | Rebind enclosing-function name |
| `lambda` | Small anonymous function expression |
| Recursion | Function calls itself |
| Annotation | Type/documentation metadata |
| First-class function | Function treated as an object |
| Higher-order function | Accepts/returns functions |
| Closure | Retains enclosing state |
| `/` | Positional-only separator |
| `*` | Keyword-only separator |
| `*iterable` | Positional argument unpacking |
| `**mapping` | Keyword argument unpacking |

------------------------------------------------------------------------

# 🧠 44. One-Minute Revision Map

``` text
FUNCTION
│
├── def
│   └── define
│
├── call
│   └── execute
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
→ module-level binding

nonlocal
→ enclosing-function binding


FUNCTIONAL CONCEPTS
│
├── lambda
├── first-class functions
├── higher-order functions
└── closures


RECURSION
│
├── base case
└── recursive case


TYPE INFORMATION
│
└── annotations
    → documentation + tooling
    → not automatic runtime validation
```

------------------------------------------------------------------------

# 🧪 45. Practice Checklist

``` text
FUNCTION BASICS
☐ Define a function with def
☐ Call a function
☐ Understand definition vs calling
☐ Use parameters
☐ Pass arguments
☐ Return values
☐ Understand None return behaviour

ARGUMENTS
☐ Positional arguments
☐ Keyword arguments
☐ Mix positional + keyword arguments correctly
☐ Default arguments
☐ Understand mutable default argument behaviour
☐ Use *args
☐ Use **kwargs
☐ Unpack positional arguments with *
☐ Unpack keyword arguments with **

SCOPE
☐ Understand local scope
☐ Understand global scope
☐ Understand enclosing scope
☐ Understand LEGB
☐ Use global
☐ Use nonlocal

FUNCTIONAL PYTHON
☐ Write lambda functions
☐ Understand first-class functions
☐ Pass functions as arguments
☐ Return functions
☐ Understand higher-order functions
☐ Understand closures

RECURSION
☐ Understand base case
☐ Understand recursive case
☐ Write a simple recursive function
☐ Understand recursion depth
☐ Know when iteration may be preferable

TYPE INFORMATION
☐ Write parameter annotations
☐ Write return annotations
☐ Understand that annotations do not automatically enforce runtime types

API DESIGN
☐ Understand positional-only parameters
☐ Understand keyword-only parameters
☐ Read complex function signatures
```

------------------------------------------------------------------------

# 🎯 46. Function Design Principles

A good function should generally have:

``` text
One clear responsibility
        ↓
Meaningful name
        ↓
Clear inputs
        ↓
Predictable behaviour
        ↓
Useful output
        ↓
Minimal hidden state
        ↓
Easy testing
```

Example:

``` python
def calculate_total(price, tax_rate):
    return price + (price * tax_rate)
```

This is easier to understand and test than a function that silently
depends on unrelated global state and performs many unrelated
operations.

### Engineering Principle

> **Make a function's inputs, behaviour, and outputs as clear as
> possible.**

------------------------------------------------------------------------

# 🔬 47. Function Execution Mental Model

When Python executes:

``` python
result = calculate(10, 20)
```

think conceptually:

``` text
Caller
  │
  │ calculate(10, 20)
  ▼
Function call
  │
  ├── Bind arguments to parameters
  ├── Execute function body
  ├── Evaluate return expression
  └── Return result
  │
  ▼
Caller receives result
```

This mental model becomes useful when learning:

``` text
scope
recursion
closures
exceptions
decorators
generators
async functions
```

------------------------------------------------------------------------

# 🏁 48. Chapter Completion

Before moving forward, you should be able to explain — not merely
memorize:

``` text
☐ What is a function?
☐ Why do we use functions?
☐ Definition vs calling
☐ Parameter vs argument
☐ Positional vs keyword arguments
☐ Default arguments
☐ Mutable default argument behaviour
☐ *args
☐ **kwargs
☐ return
☐ None return behaviour
☐ Multiple return values
☐ Local scope
☐ Enclosing scope
☐ Global scope
☐ LEGB
☐ global
☐ nonlocal
☐ lambda
☐ recursion
☐ recursion depth
☐ function annotations
☐ first-class functions
☐ higher-order functions
☐ closures
☐ argument unpacking
☐ positional-only parameters
☐ keyword-only parameters
```

------------------------------------------------------------------------

# 🚀 Next Chapter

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
> **Next chapter:** `05_OOP.md`

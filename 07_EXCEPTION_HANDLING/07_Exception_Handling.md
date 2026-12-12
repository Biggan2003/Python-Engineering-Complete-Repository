# 🐍 Python Engineering — 07. Exception Handling

> **Purpose:** Understand how Python detects, raises, propagates, catches, and manages errors so that programs can fail safely, communicate problems clearly, and recover when recovery is appropriate.
>
> This chapter moves from basic errors and `try / except` to exception hierarchy, custom exceptions, exception chaining, assertions, EAFP vs LBYL, logging, and professional exception-handling practices.
>
> **Important:** Exception handling is not about hiding errors. It is about handling expected failure conditions deliberately while allowing unexpected programming errors to remain visible.

---

# 🗺️ Chapter Roadmap

```text
07. Exception Handling
│
├── 01. Errors vs Exceptions
│   ├── Syntax Errors
│   ├── Runtime Errors
│   └── Exceptions
│
├── 02. Exception Hierarchy
│   ├── BaseException
│   ├── Exception
│   └── Built-in Exception Types
│
├── 03. try / except
│   ├── Basic Syntax
│   ├── Specific Exceptions
│   ├── Multiple Exceptions
│   └── Exception Object
│
├── 04. else / finally
│   ├── else
│   ├── finally
│   └── Execution Flow
│
├── 05. raise
│   ├── Raising Exceptions
│   ├── Re-raising
│   └── Validating Input
│
├── 06. Custom Exceptions
│   ├── Creating Exception Classes
│   ├── Custom Messages
│   └── Exception Design
│
├── 07. Exception Chaining
│   ├── raise ... from
│   ├── __cause__
│   └── __context__
│
├── 08. Assertions
│   └── assert
│
├── 09. Advanced Exception Handling
│   ├── Exception Groups
│   ├── except*
│   └── Exception Propagation
│
├── 10. Engineering Practices
│   ├── EAFP vs LBYL
│   ├── Logging Exceptions
│   ├── What Not to Catch
│   ├── Resource Safety
│   └── Best Practices
│
└── 11. Practical Application
    ├── Files
    ├── Functions
    ├── Classes
    ├── APIs
    └── Complete Example
```

---

# 🧠 01. What Is an Error?

**An error is a condition that prevents a program from performing an operation correctly or from continuing normally.**
Errors can occur because the source code is invalid, an operation is impossible, input is invalid, or an external resource is unavailable.
Python provides different mechanisms for detecting and reporting these problems depending on when and how they occur.
Understanding the difference between syntax problems and runtime exceptions is the first step toward effective debugging.

Example:

```python
print("Hello"
```

The code is syntactically incomplete, so Python cannot properly parse it.

---

# ⚠️ 02. Errors vs Exceptions

**An error is a broad term for a failure or incorrect condition, while an exception is a runtime object representing an exceptional condition that Python can raise and propagate.**
Syntax errors are detected while Python is parsing source code and normally prevent that code from executing.
Exceptions generally occur during execution and can potentially be caught and handled by the program.
In everyday Python development, developers often use "error" and "exception" interchangeably, but the distinction is useful for understanding the execution model.

```text
Source Code
    ↓
Parsing
    ↓
Syntax Error?
 ┌──┴──┐
Yes    No
 ↓      ↓
Stop   Execute
          ↓
      Exception?
       ┌──┴──┐
      Yes    No
       ↓      ↓
   Handle/   Continue
   Propagate
```

---

# 🧱 03. Syntax Errors

**A syntax error occurs when Python cannot parse source code according to the language grammar.**
Because the source cannot be parsed successfully, Python normally cannot execute the affected code as a normal program.
Syntax errors are usually caused by missing punctuation, invalid indentation, malformed expressions, or incorrect Python syntax.
A `try / except` block cannot normally catch a syntax error in the same source code because the code must be parsed before execution begins.

```python
# Missing closing parenthesis.
print("Hello"
```

Typical result:

```text
SyntaxError
```

### Common Causes

```text
Missing :
Missing )
Missing ]
Invalid indentation
Invalid syntax
Invalid keywords
Malformed expressions
```

---

# 💥 04. Runtime Errors and Exceptions

**A runtime exception occurs while Python is executing code and encounters a condition that cannot be completed normally.**
Examples include dividing by zero, accessing a missing dictionary key, opening a missing file, or converting invalid text to an integer.
Unlike syntax errors, runtime exceptions can often be caught and handled using `try / except`.
If an exception is not handled, it propagates toward the caller and may eventually terminate the program.

```python
# The code is syntactically valid.
# The failure occurs while Python executes it.
number = 10 / 0
```

Result:

```text
ZeroDivisionError
```

---

# 🏛️ 05. Exception Hierarchy

**Python exceptions are organized into an inheritance hierarchy, allowing broad or specific categories of failures to be handled.**
Most application-level exceptions inherit from `Exception`, while `BaseException` is the root of the built-in exception hierarchy.
Catching a parent exception can also catch its subclasses, which is useful when several related failures should be handled together.
Understanding the hierarchy helps you choose the narrowest meaningful exception type instead of catching everything blindly.

Simplified hierarchy:

```text
BaseException
│
├── SystemExit
├── KeyboardInterrupt
├── GeneratorExit
│
└── Exception
    │
    ├── ArithmeticError
    │   ├── ZeroDivisionError
    │   └── OverflowError
    │
    ├── LookupError
    │   ├── IndexError
    │   └── KeyError
    │
    ├── OSError
    │   ├── FileNotFoundError
    │   ├── PermissionError
    │   └── IsADirectoryError
    │
    ├── TypeError
    ├── ValueError
    ├── AttributeError
    ├── RuntimeError
    └── many others
```

---

# 🧩 06. `Exception` vs `BaseException`

**`Exception` is the normal base class for exceptions that application code is expected to catch and handle.**
`BaseException` is higher in the hierarchy and also includes control-flow-related exceptions such as `SystemExit` and `KeyboardInterrupt`.
For normal application error handling, you should generally catch `Exception` or a more specific subclass rather than catching `BaseException`.
Catching `BaseException` can accidentally intercept signals that are intended to terminate or interrupt the program.

```python
try:
    risky_operation()
except Exception as error:
    print(f"Application error: {error}")
```

### Avoid

```python
try:
    risky_operation()
except BaseException:
    pass
```

---

# 🧰 07. Common Built-in Exceptions

| Exception | Typical Meaning |
|---|---|
| `ValueError` | Correct type, invalid value |
| `TypeError` | Wrong/incompatible type |
| `IndexError` | Sequence index is out of range |
| `KeyError` | Dictionary key is missing |
| `AttributeError` | Object does not provide the requested attribute |
| `NameError` | Name is not defined |
| `ZeroDivisionError` | Division by zero |
| `FileNotFoundError` | Requested file does not exist |
| `PermissionError` | Operation lacks required permission |
| `ModuleNotFoundError` | Requested module cannot be found |
| `ImportError` | Import operation failed |
| `RuntimeError` | Generic runtime problem |
| `NotImplementedError` | Operation intentionally not implemented |

---

# 🎯 08. `ValueError`

**`ValueError` is raised when an operation receives an argument of an appropriate general type but an inappropriate value.**
The object type itself is acceptable, but the actual value cannot be processed meaningfully by the operation.
It is commonly used for validation, parsing, numeric constraints, and domain-specific input rules.
When writing your own functions, `ValueError` is often appropriate when the type is correct but the value violates a requirement.

```python
age = int("21")

if age < 0:
    raise ValueError("Age cannot be negative")
```

---

# 🧩 09. `TypeError`

**`TypeError` indicates that an operation or function received an object of an inappropriate type or incompatible types.**
It can occur when built-in operations cannot meaningfully combine or process the supplied objects.
Python itself raises `TypeError` frequently, and developers should generally avoid using `ValueError` when the fundamental problem is the object's type.
Clear type contracts and type hints can reduce many accidental type-related failures.

```python
# A string and integer cannot be added directly.
result = "10" + 5
```

Result:

```text
TypeError
```

---

# 🔍 10. `IndexError`

**`IndexError` occurs when a sequence is accessed using an index that does not exist.**
It commonly appears with lists, tuples, strings, and other indexable sequences.
The problem is not that the object is missing; rather, the requested position is outside the valid index range.
It can often be prevented by checking the sequence length or, depending on the use case, by using iteration instead of manual indexing.

```python
numbers = [10, 20, 30]

# Valid indexes are 0, 1, and 2.
print(numbers[3])
```

---

# 🔑 11. `KeyError`

**`KeyError` occurs when dictionary-style lookup requests a key that does not exist.**
It is different from `IndexError` because dictionaries are keyed mappings rather than positional sequences.
You can intentionally catch `KeyError` when a missing key represents an expected condition.
Alternatively, methods such as `dict.get()` can be useful when absence is normal and does not require an exception.

```python
user = {
    "name": "Alice"
}

print(user["email"])
```

Alternative:

```python
# Return None instead of raising KeyError when the key is absent.
email = user.get("email")
```

---

# 📄 12. `FileNotFoundError`

**`FileNotFoundError` is raised when an operation expects a filesystem path to exist but the target file cannot be found.**
It is a subclass of `OSError` and is common in scripts that read configuration files, reports, datasets, or user-provided paths.
A robust program should decide whether a missing file is an expected situation that can be recovered from or a configuration problem that should stop execution.
Checking paths and handling the exception are both valid approaches depending on the application.

```python
from pathlib import Path

file = Path("missing.txt")

try:
    content = file.read_text(encoding="utf-8")
except FileNotFoundError:
    print("The file does not exist.")
```

---

# 🧪 13. Basic `try / except`

**A `try / except` statement allows Python code to attempt an operation and define alternative behaviour if a specified exception occurs.**
Only the statements inside the `try` block are protected by that handler.
A good `try` block should normally contain only the operations that are expected to raise the exception being handled.
The `except` block should perform meaningful recovery, reporting, translation, or cleanup rather than silently hiding the problem.

```python
try:
    # This operation may raise ValueError.
    age = int(input("Enter your age: "))

except ValueError:
    # Handle invalid numeric input.
    print("Please enter a valid integer.")
```

---

# 🎯 14. Catch Specific Exceptions

**Specific exception handling means catching the narrowest exception type that represents the failure you intentionally know how to handle.**
This prevents unrelated programming errors from being accidentally hidden by the same handler.
It also makes the program's recovery behaviour easier to understand and maintain.
Broad exception handling should be reserved for carefully designed boundaries such as application-level error reporting or logging.

Prefer:

```python
try:
    age = int(user_input)
except ValueError:
    print("Invalid age.")
```

Instead of:

```python
try:
    age = int(user_input)
except:
    print("Something went wrong.")
```

---

# 🧩 15. Multiple Exception Handling

**Python allows multiple exception types to be handled by separate handlers or grouped into a single `except` clause.**
Separate handlers are useful when different exceptions require different recovery behaviour.
A tuple can be used when several exception types should receive exactly the same treatment.
The order of handlers matters because Python selects the first compatible handler.

```python
try:
    value = int(user_input)

except ValueError:
    print("Input was not a valid integer.")

except TypeError:
    print("Input had an invalid type.")
```

Grouped:

```python
except (ValueError, TypeError):
    print("Invalid input.")
```

---

# 📦 16. Exception Object

**When an exception is caught using `as`, Python provides the exception instance to the handler.**
The exception object can contain a message and other information useful for debugging or logging.
Inspecting the exception object helps explain what went wrong without losing the original exception information.
The exact attributes available depend on the exception type.

```python
try:
    number = int("abc")

except ValueError as error:
    print(error)
```

### ⚠️ The name disappears after the block

Python deletes the `as` name when the `except` block ends. Save the exception under another name if you need it later.

```python
saved = None

try:
    int("abc")
except ValueError as error:
    saved = error

# print(error)   # NameError
print(type(saved).__name__)
```

Output:

```text
ValueError
```

---

# ➡️ 17. `else`

**The `else` block of a `try` statement runs only when the `try` block completes without raising an exception.**
It is useful for separating successful-path logic from the code that is actually being protected by exception handling.
This keeps the `try` block small and reduces the chance of accidentally catching exceptions raised by unrelated code.
The `else` block is optional and runs before `finally`.

```python
try:
    # Only the conversion is protected.
    number = int("100")

except ValueError:
    print("Invalid number.")

else:
    # Runs only when conversion succeeds.
    print(f"Valid number: {number}")
```

Flow:

```text
try
 ↓
Exception?
 ├── Yes → except
 └── No  → else
              ↓
           finally
```

---

# 🧹 18. `finally`

**The `finally` block contains code that Python executes when the `try` statement is leaving, whether an exception occurred or not.**
It is designed for cleanup operations that must happen regardless of success or failure.
Typical examples include releasing resources, closing connections, or restoring temporary state.
For file resources, a context manager is generally preferable to manually using `finally` for closing the file.

```python
file = None

try:
    file = open("data.txt", "r", encoding="utf-8")
    content = file.read()

finally:
    # Cleanup happens regardless of success or failure.
    if file is not None:
        file.close()
```

### ⚠️ Do not `return` inside `finally`

A `return` in `finally` silently discards an active exception and replaces any earlier return value.

```python
def risky():
    try:
        return 1 / 0
    finally:
        return "hidden"   # the ZeroDivisionError is lost


print(risky())
```

Output:

```text
hidden
```

Python 3.14 and later emit a `SyntaxWarning` for this pattern.

---

# 🔄 19. Complete `try / except / else / finally` Flow

```python
try:
    # Risky operation.
    number = int("50")

except ValueError:
    # Runs if ValueError occurs.
    print("Conversion failed.")

else:
    # Runs only when no exception occurs.
    print("Conversion succeeded.")

finally:
    # Runs during cleanup regardless of the outcome.
    print("Finished.")
```

Mental model:

```text
             try
              │
       ┌──────┴──────┐
       ↓             ↓
   exception      success
       ↓             ↓
    except         else
       └──────┬──────┘
              ↓
           finally
```

---

# 🚨 20. `raise`

**The `raise` statement explicitly raises an exception at a chosen point in the program.**
It is commonly used when input violates a function's contract or when a domain-specific failure must be communicated to the caller.
Raising an exception is preferable to silently returning incorrect data when the operation cannot satisfy its contract.
The exception type should describe the nature of the failure as precisely as practical.

```python
def withdraw(balance, amount):

    # Validate the business rule.
    if amount <= 0:
        raise ValueError("Amount must be positive")

    if amount > balance:
        raise ValueError("Insufficient balance")

    return balance - amount
```

---

# 🔁 21. Re-Raising an Exception

**Re-raising means allowing a caught exception to continue propagating after performing some local action such as logging or cleanup.**
Inside an `except` block, a bare `raise` preserves the original exception and its traceback.
This is useful when the current layer cannot meaningfully recover but still needs to record information or perform cleanup.
Do not catch and re-raise every exception automatically; only do so when the current layer has a clear responsibility.

```python
try:
    process_data()

except ValueError:
    # Perform local logging or cleanup.
    print("Processing failed.")

    # Preserve the original exception and traceback.
    raise
```

---

# 🧱 22. Custom Exceptions

**A custom exception is a user-defined exception class created to represent a meaningful application-specific failure condition.**
Custom exceptions allow callers to distinguish domain failures from unrelated built-in errors.
They make large systems easier to reason about because the exception type itself communicates the category of failure.
Custom exceptions should usually inherit from `Exception` or an appropriate existing application exception.

```python
class InsufficientBalanceError(Exception):
    """Raised when an account lacks enough balance."""
    pass
```

Use it:

```python
raise InsufficientBalanceError("Not enough balance.")
```

---

# 🏗️ 23. Exception Hierarchies in Applications

**A larger application can define a small hierarchy of custom exceptions so related failures can be handled together while specific failures remain distinguishable.**
A common pattern is to create one application-level base exception and derive domain-specific exceptions from it.
This allows a high-level boundary to catch all expected application failures while lower layers can still catch specific subclasses.
The hierarchy should reflect meaningful domain relationships rather than becoming unnecessarily large.

```python
class ApplicationError(Exception):
    """Base exception for expected application failures."""


class AuthenticationError(ApplicationError):
    """Authentication failed."""


class AuthorizationError(ApplicationError):
    """User is authenticated but not authorized."""
```

---

# 🔗 24. Exception Chaining

**Exception chaining records the relationship between an exception being handled and a new exception raised while handling it.**
This preserves useful diagnostic context when a low-level implementation detail needs to be translated into a higher-level application error.
Python supports explicit chaining with `raise new_exception from original_exception`.
This allows callers to see both the high-level failure and the underlying cause.

```python
try:
    # Low-level parsing operation.
    value = int("abc")

except ValueError as error:

    # Translate the low-level error into a domain-level error.
    raise RuntimeError("Could not parse configuration.") from error
```

Mental model:

```text
ValueError
    ↓
original cause
    ↓
RuntimeError
    ↓
higher-level meaning
```

### Hiding the original error

When the low-level cause would only confuse the caller, `from None` removes it from the traceback.

```python
def get_setting(settings, name):
    try:
        return settings[name]
    except KeyError:
        raise ValueError(f"Unknown setting: {name}") from None
```

Use it deliberately. During debugging the original cause is usually valuable.

### Adding context without a new exception

Since Python 3.11, `add_note()` attaches extra information that appears in the traceback.

```python
try:
    try:
        int("abc")
    except ValueError as error:
        error.add_note("While reading row 7 of students.csv")
        raise
except ValueError as error:
    print(error.__notes__)
```

Output:

```text
['While reading row 7 of students.csv']
```

---

# 🧠 25. `__cause__` and `__context__`

**`__cause__` and `__context__` store information about relationships between exceptions during exception handling.**
`__cause__` is explicitly established when using `raise ... from ...`.
`__context__` records an exception that was active when another exception occurred during handling, even when explicit chaining was not requested.
These attributes are useful for understanding why a traceback can contain more than one exception.

```python
try:
    int("abc")

except ValueError as error:
    try:
        raise RuntimeError("Configuration error")
    except RuntimeError as new_error:
        print(new_error.__context__)
```

---

# 🧯 26. Assertions

**An assertion is a development-time check that verifies an assumption about program state using the `assert` statement.**
If the condition is false, Python raises `AssertionError`, optionally with a supplied message.
Assertions are useful for internal invariants and assumptions that indicate a programming or logic error when violated.
They should not be used as the primary mechanism for validating untrusted user input because assertions can be disabled with Python optimization options.

```python
age = 20

# Verify an internal assumption.
assert age >= 0, "Age must not be negative"
```

### Do Not Use for

```text
User authentication
Permission checks
Security validation
Required production input validation
```

---

# 🧠 27. EAFP

**EAFP stands for "Easier to Ask Forgiveness than Permission" and describes a Python style that attempts an operation and handles an exception if the operation fails.**
It is often natural in Python because many operations can be attempted directly and failure can be handled locally.
EAFP avoids duplicating checks when the actual operation itself is the most reliable test.
However, it should not be used as an excuse to catch broad exceptions and ignore failures.

```python
try:
    value = data["username"]
except KeyError:
    value = "Guest"
```

---

# 👀 28. LBYL

**LBYL stands for "Look Before You Leap" and means checking a condition before performing an operation that might fail.**
It can make some logic explicit when the check is cheap and reliable.
However, the state can change between the check and the actual operation in concurrent or external-resource scenarios.
Python code often uses EAFP where the operation itself provides a reliable and simpler failure mechanism.

```python
if "username" in data:
    value = data["username"]
else:
    value = "Guest"
```

### EAFP vs LBYL

```text
EAFP
→ Try first
→ Handle failure

LBYL
→ Check first
→ Perform operation
```

Neither is universally correct.

---

# 🪵 29. Logging Exceptions

**Exception logging records useful information about failures so developers or operators can diagnose problems after the program continues or terminates.**
Logging is more appropriate for production diagnostics than scattering `print()` statements throughout application code.
When logging an exception, preserving the traceback is often important because the exception message alone may not reveal where the failure originated.
Logs should never expose passwords, API keys, tokens, or other sensitive information.

```python
import logging

logging.basicConfig(level=logging.INFO)

try:
    result = 10 / 0

except ZeroDivisionError:
    # logger.exception() records the message and traceback.
    logging.exception("Calculation failed.")
```

---

# 🔥 30. Exception Propagation

**Exception propagation is the process by which an unhandled exception moves from the current function toward its callers until a compatible handler is found.**
If no handler is found, the exception eventually reaches the top-level execution boundary and Python reports it as an unhandled exception.
This allows lower-level functions to report failures without deciding how every caller should recover.
Good architecture often lets low-level code raise meaningful exceptions while an appropriate higher layer decides how to present or recover from them.

```text
main()
  ↓
service()
  ↓
repository()
  ↓
exception
  ↑
repository cannot handle
  ↑
service cannot handle
  ↑
main handles
```

---

# 🧩 31. Exceptions in Functions

**Functions should raise exceptions when they cannot satisfy their documented contract or when an expected operation fails.**
The function should generally avoid catching an exception unless it can perform meaningful local recovery, translation, or cleanup.
Allowing exceptions to propagate can keep business logic cleaner because callers can decide what recovery is appropriate.
Clear exception types and messages make function contracts easier to understand and test.

```python
def divide(a, b):

    # Prevent division by zero.
    if b == 0:
        raise ValueError("b must not be zero")

    return a / b
```

---

# 🧱 32. Exceptions in Classes

**Classes can define and raise domain-specific exceptions when an object's state or operation violates its rules.**
This is useful when the failure belongs to the business concept represented by the class.
A class should not normally catch exceptions merely to hide them; it should either recover meaningfully or communicate the failure to its caller.
Custom exception classes can make domain-level failures explicit.

```python
class Account:

    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):

        # Reject invalid amounts.
        if amount > self.balance:
            raise ValueError("Insufficient balance")

        self.balance -= amount
```

---

# 📁 33. Exceptions and File Handling

**Filesystem operations can fail for many reasons, including missing files, permission problems, invalid paths, and unavailable resources.**
Python provides specific `OSError` subclasses so applications can respond differently to different filesystem conditions.
Catching the exact failure you understand makes file-processing programs more reliable and easier to debug.
For resource cleanup, combine exception handling with `with` or another appropriate context manager.

```python
from pathlib import Path

file = Path("config.json")

try:
    content = file.read_text(encoding="utf-8")

except FileNotFoundError:
    print("Configuration file is missing.")

except PermissionError:
    print("Permission denied.")
```

---

# 🌐 34. Exceptions in APIs and External Systems

**External systems such as APIs, databases, filesystems, and network services can fail for reasons outside the program's direct control.**
A robust application should distinguish expected operational failures from programming bugs.
Network timeouts, authentication failures, invalid responses, and unavailable services may require retries, fallback behaviour, user-facing messages, or escalation.
The correct strategy depends on whether the operation is safe to retry and whether the failure is transient or permanent.

```text
Application
    ↓
External API
    ↓
Success?
 ┌──┴──┐
Yes    No
 ↓      ↓
Use   Classify failure
       ├── Retry?
       ├── Fallback?
       ├── Report?
       └── Fail?
```

---

# 🧪 35. Exception Groups

**An exception group allows multiple independent exceptions to be represented together as one grouped failure.**
Python 3.11 introduced `ExceptionGroup` and the `except*` syntax to handle different subsets of exceptions within a group.
This is especially relevant to concurrent or parallel operations where several tasks can fail independently.
For ordinary single-failure control flow, normal `try / except` remains the simpler and more appropriate tool.

```python
errors = [
    ValueError("Invalid value"),
    TypeError("Invalid type"),
]

raise ExceptionGroup("Multiple failures", errors)
```

Handle:

```python
try:
    raise ExceptionGroup(
        "Validation errors",
        [
            ValueError("Bad value"),
            TypeError("Bad type"),
        ],
    )

except* ValueError as error_group:
    print("Value errors:", error_group)

except* TypeError as error_group:
    print("Type errors:", error_group)
```

---

# 🧠 36. When NOT to Catch an Exception

**An exception should not be caught merely because the program can technically catch it.**
If the current layer cannot recover, improve the error, perform required cleanup, or add meaningful context, catching it may only hide the real problem.
Unexpected programming errors such as logic mistakes should usually remain visible during development.
Over-catching creates fragile systems where failures are silently converted into incorrect behaviour.

Avoid:

```python
try:
    important_operation()
except Exception:
    pass
```

This is one of the most dangerous exception-handling patterns in application code.

---

# 🚫 37. Bare `except`

**A bare `except:` catches every exception derived from `BaseException`, including exceptions that normally signal interruption or process termination.**
It also provides no information about which failure the program expected to handle.
This can hide bugs and make debugging extremely difficult.
Use a specific exception type or, at carefully chosen boundaries, `except Exception`.

Avoid:

```python
try:
    operation()
except:
    pass
```

Prefer:

```python
try:
    operation()
except ValueError as error:
    print(f"Invalid value: {error}")
```

---

# 🧹 38. Keep `try` Blocks Small

**A `try` block should generally contain only the operation or small group of operations whose exceptions you intentionally want to handle.**
A large `try` block can accidentally catch exceptions raised by unrelated code and send them down the wrong recovery path.
Small protected regions make the relationship between an operation and its expected failure explicit.
This improves debugging, readability, and correctness.

Avoid:

```python
try:
    load_data()
    process_data()
    save_data()
    send_email()
except ValueError:
    handle_error()
```

Prefer protecting the operation whose failure you understand.

---

# 🎯 39. Exception Messages

**An exception message should explain enough context for a developer or caller to understand what failed and why.**
Good messages identify the relevant operation or value without exposing sensitive information.
Messages should be specific rather than generic phrases such as "Something went wrong."
For reusable libraries, the exception type should carry the category while the message provides useful instance-specific context.

```python
raise ValueError(
    f"Age must be between 0 and 120, received {age}."
)
```

---

# 🧬 40. Exception Translation

**Exception translation means catching a low-level exception and raising a higher-level exception that better matches the abstraction of the current layer.**
This prevents upper layers from depending unnecessarily on implementation-specific exceptions.
The original exception should often be preserved through explicit chaining so that debugging information is not lost.
Translation is particularly useful across boundaries such as database, filesystem, network, and domain layers.

```python
try:
    database.connect()

except ConnectionError as error:
    # Translate infrastructure failure into an application-level error.
    raise ApplicationError(
        "Database is unavailable."
    ) from error
```

---

# 🧠 41. Exception Handling Architecture

A professional application can separate responsibilities:

```text
Low-Level Layer
    ↓
Detect failure
    ↓
Raise meaningful exception
    ↓
Service Layer
    ↓
Translate / recover if appropriate
    ↓
Application Boundary
    ↓
Log + respond appropriately
```

The key idea:

```text
Detect
   ↓
Communicate
   ↓
Handle at the correct layer
```

---

# 🧪 42. Complete Practical Example

```python
# Import json because the application will load structured data.
import json

# Import logging so failures can be recorded with useful diagnostics.
import logging

# Import Path for safe and readable filesystem path handling.
from pathlib import Path


# Configure basic application logging.
# In a production application, logging configuration is usually
# centralized rather than configured independently in every module.
logging.basicConfig(level=logging.INFO)


# Define a base exception for expected configuration failures.
# Higher-level application code can catch this base class when it
# wants to handle all configuration-related failures together.
class ConfigurationError(Exception):
    """Base exception for configuration-related failures."""


# Define a more specific configuration exception.
# It allows callers to distinguish missing configuration from
# other configuration problems.
class ConfigurationFileError(ConfigurationError):
    """Raised when the configuration file cannot be loaded."""


# Load application configuration from a JSON file.
def load_config(path: Path) -> dict:
    """
    Load and return application configuration.

    Raises:
        ConfigurationFileError:
            If the configuration file cannot be read or parsed.
    """

    try:
        # Open the file through pathlib.
        # The with statement guarantees proper resource cleanup.
        with path.open("r", encoding="utf-8") as file:

            # Convert JSON text into a Python dictionary.
            return json.load(file)

    except FileNotFoundError as error:
        # The file does not exist.
        # Translate the low-level filesystem exception into
        # an application-specific exception.
        raise ConfigurationFileError(
            f"Configuration file not found: {path}"
        ) from error

    except json.JSONDecodeError as error:
        # The file exists but contains invalid JSON.
        # Again, expose a domain-specific error to the caller while
        # preserving the original parsing exception as the cause.
        raise ConfigurationFileError(
            f"Invalid JSON configuration: {path}"
        ) from error

    except PermissionError as error:
        # The application found the file but cannot read it.
        raise ConfigurationFileError(
            f"Permission denied while reading: {path}"
        ) from error


# Validate the loaded configuration.
def validate_config(config: dict) -> None:
    """
    Validate required application configuration.

    Raises:
        ConfigurationError:
            If a required setting is missing or invalid.
    """

    # Check that the required database URL exists.
    if "database_url" not in config:

        # Raise a domain-specific exception because the configuration
        # does not satisfy the application's required contract.
        raise ConfigurationError(
            "Required setting 'database_url' is missing."
        )


# Application entry point.
def main() -> None:
    """Run the application configuration workflow."""

    # Define the location of the configuration file.
    config_path = Path("config.json")

    try:
        # Load configuration from disk.
        config = load_config(config_path)

        # Validate the loaded configuration.
        validate_config(config)

    except ConfigurationError:
        # This is the application boundary where the program knows
        # how to report configuration failures.
        # logger.exception() preserves the traceback for debugging.
        logging.exception("Application configuration failed.")

        # Re-raise the exception so the caller or process boundary
        # can decide the final exit behaviour.
        raise

    else:
        # This block executes only when configuration loading and
        # validation complete successfully.
        logging.info("Configuration loaded successfully.")

    finally:
        # This block executes regardless of success or failure.
        # It can be used for final cleanup or status reporting.
        logging.info("Configuration workflow finished.")


# Run the application only when this file is executed directly.
# Importing this module will not automatically execute main().
if __name__ == "__main__":
    main()
```

### 🔍 Concepts Demonstrated

```text
Built-in Exceptions
        ↓
FileNotFoundError
PermissionError
JSONDecodeError

Custom Exceptions
        ↓
ConfigurationError
ConfigurationFileError

Exception Handling
        ↓
try / except / else / finally

Exception Translation
        ↓
Low-level error
        ↓
Domain-level error

Exception Chaining
        ↓
raise ... from ...

Resource Management
        ↓
with open(...)

Logging
        ↓
logging.exception()

Entry Point
        ↓
if __name__ == "__main__"
```

---

# 🌍 43. Real-Life Project Applications

Exception handling appears throughout real software:

```text
Backend API
    ↓
Invalid request
    → validation exception

Database
    ↓
Connection failure
    → database exception

Authentication
    ↓
Invalid credentials
    → authentication exception

File System
    ↓
Missing configuration
    → FileNotFoundError / custom exception

External API
    ↓
Timeout
    → retry / fallback / error response

Data Processing
    ↓
Malformed input
    → validation / parsing exception

CLI Application
    ↓
Invalid command
    → user-friendly error message
```

The important engineering question is not:

```text
"Can I catch this exception?"
```

It is:

```text
"What should the application do when this failure occurs?"
```

---

# 💻 44. Laptop-Level Applications

You can use exception handling in everyday Python automation:

```text
📁 File organization
→ File may not exist.

📄 Batch file processing
→ One file may be corrupted.

📊 CSV processing
→ A row may contain invalid data.

🧾 JSON configuration
→ File may contain malformed JSON.

🌐 Internet automation
→ Network may fail.

📦 Package scripts
→ A dependency may be unavailable.

💾 Backup scripts
→ Permission or disk errors may occur.
```

A good script should decide which failures are recoverable and which should stop execution.

---

# 🧠 45. Professional Exception Handling Rules

```text
✅ Catch specific exceptions.

✅ Keep try blocks small.

✅ Raise meaningful exceptions.

✅ Use custom exceptions for meaningful domain failures.

✅ Preserve original causes with raise ... from.

✅ Log unexpected failures with traceback information.

✅ Use with for resource management.

✅ Let exceptions propagate when the current layer cannot recover.

✅ Translate low-level errors at appropriate architectural boundaries.

✅ Keep user-facing messages separate from internal diagnostic details.

✅ Never expose secrets in exception messages or logs.

✅ Use assertions for internal invariants, not security validation.

✅ Consider EAFP and LBYL based on the actual operation.

❌ Do not use bare except.

❌ Do not use except Exception: pass.

❌ Do not catch errors merely to hide them.

❌ Do not use exceptions as normal control flow when simpler logic is clearer.
```

---

# 🎤 46. Interview Perspective

### What is an exception?

An exception is a runtime object representing an exceptional condition that interrupts normal execution and can be handled or propagated.

### Difference between syntax error and exception?

```text
Syntax Error
→ detected during parsing

Exception
→ generally occurs during runtime
```

### What is `try / except`?

A control structure that allows risky operations to be attempted and specified exceptions to be handled.

### Why catch specific exceptions?

Because it prevents unrelated failures from being hidden and makes recovery behaviour explicit.

### What does `else` do?

It runs when the `try` block completes successfully without raising an exception.

### What does `finally` do?

It executes when leaving the `try` statement and is intended for cleanup that must occur regardless of success or failure.

### What does `raise` do?

It explicitly raises an exception.

### What is a custom exception?

A user-defined exception class representing an application-specific failure condition.

### What is exception chaining?

It preserves the relationship between a higher-level exception and the lower-level exception that caused it.

### What is `raise ... from ...`?

Explicitly establishes the original exception as the cause of the newly raised exception.

### What is EAFP?

Attempt the operation first and handle the failure if it occurs.

### What is LBYL?

Check whether an operation is likely to succeed before performing it.

### Why avoid bare `except`?

It catches too broadly and can hide serious errors and interrupt signals.

### Why avoid `except Exception: pass`?

Because it silently discards failures and makes debugging extremely difficult.

### What is `ExceptionGroup`?

A mechanism for representing multiple exceptions together, especially useful for concurrent operations.

### What is `except*`?

Syntax for handling matching subsets of exceptions inside an `ExceptionGroup`.

---

# 🧪 47. Important Self-Test — 35 Questions

> **Rule:** Close the notes and explain these questions from memory. If you cannot explain one clearly, return to the detailed section instead of memorizing the answer.

```text
1. What is the difference between an error and an exception?

2. What is the difference between a SyntaxError and a runtime exception?

3. What is the Python exception hierarchy?

4. What is the difference between BaseException and Exception?

5. What are ValueError and TypeError, and when would you use each?

6. What is the difference between IndexError and KeyError?

7. What is FileNotFoundError, and when does it occur?

8. What does try / except do?

9. Why should you catch specific exceptions instead of using bare except?

10. What does "except Exception as error" mean?

11. How does Python choose which except block to execute?

12. What is the purpose of the else block?

13. What is the purpose of the finally block?

14. What happens if an exception occurs inside a try block?

15. What happens if an exception is not handled?

16. What does raise do?

17. What is the difference between raising and re-raising an exception?

18. What is a custom exception, and why would you create one?

19. How should custom exceptions be organized in a large project?

20. What is exception propagation?

21. What is exception chaining?

22. What does raise ... from ... do?

23. What are __cause__ and __context__?

24. What is an assertion, and when should assert be used?

25. Why should assert not be used for security or user-input validation?

26. What is EAFP?

27. What is LBYL?

28. What are the advantages and disadvantages of EAFP and LBYL?

29. Why is "except Exception: pass" considered dangerous?

30. Why should try blocks generally be kept small?

31. When should an exception be logged?

32. Why should low-level exceptions sometimes be translated into
    higher-level custom exceptions?

33. What is ExceptionGroup, and why was it introduced?

34. What is except*, and how is it different from except?

35. In a real Python project, where should an exception be detected,
    translated, logged, recovered from, or allowed to propagate?
```

---

# ⚡ 48. Quick Revision

```text
ERROR
→ Broad term for a failure condition.

SYNTAX ERROR
→ Python cannot parse the source code.

EXCEPTION
→ Runtime failure represented by an exception object.

BASEEXCEPTION
→ Root of Python's built-in exception hierarchy.

EXCEPTION
→ Normal base class for application-level exceptions.

VALUEERROR
→ Correct type, invalid value.

TYPEERROR
→ Incompatible or incorrect type.

INDEXERROR
→ Sequence index does not exist.

KEYERROR
→ Dictionary key does not exist.

FILENOTFOUNDERROR
→ Requested file cannot be found.

TRY
→ Attempt risky operation.

EXCEPT
→ Handle a specified failure.

ELSE
→ Run only when try succeeds.

FINALLY
→ Run during exit/cleanup regardless of outcome.

RAISE
→ Explicitly create/propagate an exception.

RE-RAISE
→ Catch, perform local work, then preserve propagation.

CUSTOM EXCEPTION
→ Application-specific failure type.

EXCEPTION CHAINING
→ Preserve relationship between high-level and low-level failures.

ASSERT
→ Check an internal assumption.

EAFP
→ Try first, handle failure.

LBYL
→ Check first, then operate.

PROPAGATION
→ Unhandled exception moves toward callers.

LOGGING
→ Record failure information for diagnosis.

EXCEPTIONGROUP
→ Group multiple independent exceptions.

except*
→ Handle matching subsets of ExceptionGroup.

BEST PRACTICE
→ Catch only what you understand and handle meaningfully.
```

---

# 🧠 49. Final Mental Model

```text
                 FAILURE
                    │
          ┌─────────┴─────────┐
          ↓                   ↓
     Syntax Problem      Runtime Problem
          │                   │
          ↓                   ↓
      SyntaxError          Exception
                              │
                    ┌─────────┴─────────┐
                    ↓                   ↓
                 Catch               Propagate
                    │                   │
                    ↓                   ↓
             Can we recover?       Caller handles
                │      │
               Yes     No
                │      │
                ↓      ↓
             Handle   Re-raise
                         │
                         ↓
                  Translate if needed
                         │
                         ↓
                       Log
                         │
                         ↓
                    Application
                     Boundary
```

---

# 🏆 50. Exception Handling Decision Tree

```text
An operation can fail
        │
        ↓
Is the failure expected?
        │
   ┌────┴────┐
   No        Yes
   │          │
   ↓          ↓
Let it     Can you recover?
propagate      │
            ┌──┴──┐
           Yes    No
            │      │
            ↓      ↓
          Handle  Propagate
            │
            ↓
Need more context?
            │
           Yes
            ↓
       Translate
            │
            ↓
    raise ... from ...
```

---

# ✅ 51. Chapter Completion Checklist

```text
FOUNDATION
☐ I understand errors vs exceptions.
☐ I understand SyntaxError.
☐ I understand runtime exceptions.
☐ I understand the exception hierarchy.
☐ I understand BaseException vs Exception.

BUILT-IN EXCEPTIONS
☐ ValueError
☐ TypeError
☐ IndexError
☐ KeyError
☐ FileNotFoundError
☐ PermissionError
☐ AttributeError
☐ NameError
☐ ZeroDivisionError

HANDLING
☐ try
☐ except
☐ Multiple except blocks
☐ Exception tuples
☐ Exception objects
☐ else
☐ finally
☐ Execution flow

RAISING
☐ raise
☐ Re-raise
☐ Custom exceptions
☐ Exception hierarchies
☐ Exception propagation

ADVANCED
☐ Exception chaining
☐ raise ... from ...
☐ __cause__
☐ __context__
☐ Assertions
☐ ExceptionGroup
☐ except*

ENGINEERING
☐ EAFP
☐ LBYL
☐ Logging
☐ Small try blocks
☐ Specific exception handling
☐ Exception translation
☐ Resource safety
☐ Avoid bare except
☐ Avoid silent exception handling
☐ Protect sensitive information

PRACTICAL
☐ File operations
☐ Configuration loading
☐ API/external failures
☐ Function validation
☐ Class/domain failures

REVISION
☐ I can answer the 35 self-test questions.
☐ I can explain exception flow without notes.
☐ I know when NOT to catch an exception.
```

---

# 🚀 Next Chapter

```text
01. Python Foundation
        ↓
02. Core Python
        ↓
03. Data Structures
        ↓
04. Functions
        ↓
05. OOP
        ↓
06. Modules, Packages & File Handling
        ↓
07. Exception Handling
        ↓
08. Standard Library
```

> **Detailed learning:** `07_Exception_Handling.md`
>
> **Next revision:** `07_Revision_Exception_Handling.md`
>
> **Next chapter:** `08_Standard_Library.md`

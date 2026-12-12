# 🐍 Python Engineering — 07. Revision: Exception Handling

> **Purpose:** Quick but concept-rich revision of Python Exception Handling.
>
> Read this file after completing `07_Exception_Handling.md`.
>
> **Rule:** Understand the concept first, then scan the code.

---

# 🧭 Complete Mental Map

```text
Exception Handling
│
├── Errors vs Exceptions
├── Syntax vs Runtime Errors
├── Exception Hierarchy
├── Built-in Exceptions
├── try / except
├── Multiple except
├── else
├── finally
├── raise
├── Re-raise
├── Custom Exceptions
├── Exception Chaining
├── Assertions
├── EAFP vs LBYL
├── Logging
├── ExceptionGroup
├── except*
└── Best Practices
```

---

# 🚨 01. Error vs Exception

**Error** is a broad term for any failure in a program.

**Exception** is a runtime object representing a failure that Python can raise and potentially handle.

```text
Syntax Error
→ Parsing time

Exception
→ Runtime
```

Example:

```python
10 / 0
# ZeroDivisionError
```

---

# 🧱 02. Syntax Error vs Runtime Exception

| Syntax Error | Runtime Exception |
|---|---|
| Happens before execution | Happens during execution |
| Code cannot run | Program may continue if handled |
| Parser detects it | Runtime detects it |

```python
print("Hello"
# SyntaxError
```

```python
int("abc")
# ValueError
```

---

# 🏛️ 03. Exception Hierarchy

```text
BaseException
│
├── SystemExit
├── KeyboardInterrupt
└── Exception
    ├── ValueError
    ├── TypeError
    ├── IndexError
    ├── KeyError
    ├── FileNotFoundError
    └── RuntimeError
```

### Quick Recall

```text
Catch Exception
Not BaseException
```

---

# 📚 04. Common Built-in Exceptions

| Exception | Meaning |
|---|---|
| ValueError | Correct type, wrong value |
| TypeError | Wrong type |
| IndexError | Sequence index out of range |
| KeyError | Missing dictionary key |
| AttributeError | Missing attribute |
| NameError | Variable not defined |
| ZeroDivisionError | Division by zero |
| FileNotFoundError | File missing |
| PermissionError | Permission denied |

---

# 🧪 05. try / except

Purpose:

- Run risky code safely.
- Handle expected failures.

```python
try:
    age = int(input("Age: "))

except ValueError:
    print("Invalid age.")
```

Flow:

```text
try
 ↓
Exception?
 ├── Yes → except
 └── No  → Continue
```

---

# 🎯 06. Catch Specific Exceptions

Prefer:

```python
try:
    value = int(user_input)

except ValueError:
    print("Invalid number.")
```

Avoid:

```python
try:
    value = int(user_input)

except:
    pass
```

**Rule**

```text
Catch what you understand.
```

---

# 📦 07. Multiple Exceptions

Different handling:

```python
try:
    value = int(user_input)

except ValueError:
    print("Bad value.")

except TypeError:
    print("Bad type.")
```

Same handling:

```python
except (ValueError, TypeError):
    print("Invalid input.")
```

---

# ➕ 08. else

Runs only when **no exception** occurs.

```python
try:
    number = int("100")

except ValueError:
    print("Failed")

else:
    print("Success")
```

---

# 🧹 09. finally

Runs **every time**.

Use it for cleanup.

```python
file = None

try:
    file = open("data.txt", encoding="utf-8")

finally:
    if file:
        file.close()
```

Better:

```python
with open("data.txt", encoding="utf-8") as file:
    pass
```

⚠️ Never `return` inside `finally`: it silently hides the active exception.

---

# 🚨 10. raise

Raise your own exception.

```python
def withdraw(balance, amount):

    if amount > balance:
        raise ValueError("Insufficient balance")

    return balance - amount
```

---

# 🔁 11. Re-raise

Keep the original exception.

```python
try:
    process()

except ValueError:
    print("Failed")
    raise
```

---

# 🧱 12. Custom Exceptions

Create meaningful application errors.

```python
class AuthenticationError(Exception):
    pass
```

Use:

```python
raise AuthenticationError("Invalid credentials")
```

---

# 🏗️ 13. Exception Hierarchy for Projects

```python
class ApplicationError(Exception):
    pass


class DatabaseError(ApplicationError):
    pass


class AuthenticationError(ApplicationError):
    pass
```

Benefits:

- Cleaner architecture
- Easier handling
- Better debugging

---

# 🔗 14. Exception Chaining

Keep the original cause.

```python
try:
    int("abc")

except ValueError as error:
    raise RuntimeError(
        "Configuration error"
    ) from error
```

Mental model:

```text
Low-level error
      ↓
High-level error
```

Two related tools:

| Syntax | Effect |
|---|---|
| `raise NewError(...) from None` | Hides the original cause from the traceback |
| `error.add_note("...")` | Adds context to the same exception (Python 3.11+) |

---

# 🔍 15. `__cause__` vs `__context__`

| Attribute | Meaning |
|---|---|
| `__cause__` | Explicit chaining |
| `__context__` | Automatic chaining |

---

# 🧯 16. Assertions

Use assertions for **developer assumptions**.

```python
age = 20

assert age >= 0
```

Do **not** use for:

- Login
- Password checking
- Security validation

---

# 🧠 17. EAFP

> Easier to Ask Forgiveness than Permission.

Try first.

```python
try:
    username = data["username"]

except KeyError:
    username = "Guest"
```

---

# 👀 18. LBYL

> Look Before You Leap.

Check first.

```python
if "username" in data:
    username = data["username"]

else:
    username = "Guest"
```

Comparison:

```text
EAFP
Try
 ↓
Handle

LBYL
Check
 ↓
Operate
```

---

# 🪵 19. Logging Exceptions

Use logging instead of print.

```python
import logging

logging.basicConfig(level=logging.INFO)

try:
    10 / 0

except ZeroDivisionError:
    logging.exception("Calculation failed.")
```

---

# 🌊 20. Exception Propagation

```text
main()
 ↓
service()
 ↓
repository()
 ↓
Exception
 ↑
Propagate
 ↑
main handles
```

Low-level code:

- Detect

High-level code:

- Decide

---

# 📁 21. File Exceptions

```python
from pathlib import Path

try:
    Path("config.json").read_text()

except FileNotFoundError:
    print("Missing config.")
```

---

# 🌐 22. External Systems

Real-world failures:

```text
API timeout

Database offline

Permission denied

Missing file

Network error
```

Ask:

```text
Retry?

Fallback?

Report?

Fail?
```

---

# ⚡ 23. ExceptionGroup

Python 3.11 feature.

```python
raise ExceptionGroup(
    "Multiple failures",
    [
        ValueError("Bad value"),
        TypeError("Bad type"),
    ]
)
```

Handle:

```python
try:
    raise ExceptionGroup("Failures", [ValueError("Bad value")])
except* ValueError as group:
    print(group.exceptions)
```

---

# 🚫 24. Dangerous Patterns

Never do this:

```python
except:
    pass
```

Or:

```python
except Exception:
    pass
```

These hide real bugs.

---

# 🎯 25. Small try Blocks

Avoid:

```python
try:
    load()
    process()
    save()
```

Better:

```python
data = load()

try:
    process(data)

except ValueError:
    handle()
```

---

# 🧩 26. Exception Translation

Translate low-level errors.

```python
try:
    database.connect()

except ConnectionError as error:
    raise ApplicationError(
        "Database unavailable"
    ) from error
```

---

# 🏗️ 27. Engineering Workflow

```text
Detect
 ↓
Raise
 ↓
Propagate
 ↓
Translate
 ↓
Log
 ↓
Handle
```

Each layer has a different responsibility.

---

# 🌍 28. Real-Life Applications

| Project | Exception |
|---|---|
| Login | AuthenticationError |
| Banking | InsufficientBalanceError |
| API | TimeoutError |
| File Reader | FileNotFoundError |
| JSON Config | JSONDecodeError |
| Database | ConnectionError |

---

# 💻 29. Laptop Automation

Use exception handling for:

```text
File renaming

Folder cleanup

CSV processing

JSON parsing

Backup scripts

Internet automation
```

One bad file should not always stop the entire automation.

---

# 🧪 30. Complete Practical Example

```python
# Import required modules.
import json
import logging
from pathlib import Path

# Configure basic logging.
logging.basicConfig(level=logging.INFO)


# Create a custom exception.
class ConfigurationError(Exception):
    """Raised when configuration cannot be loaded."""


# Load configuration safely.
def load_config(path: Path):

    try:
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError as error:
        raise ConfigurationError(
            "Configuration file missing."
        ) from error


# Main application workflow.
def main():

    try:
        config = load_config(Path("config.json"))

    except ConfigurationError:
        logging.exception("Application failed.")
        raise

    else:
        logging.info("Configuration loaded successfully.")

    finally:
        logging.info("Application finished.")


# Run only when executed directly.
if __name__ == "__main__":
    main()
```

### Concepts Used

```text
try
except
raise
Custom Exception
Exception Chaining
Logging
finally
```

---

# 🎤 31. Interview Questions

1. What is an exception?
2. Difference between SyntaxError and ValueError?
3. Why catch specific exceptions?
4. What does finally do?
5. What does else do?
6. Why use raise?
7. What is a custom exception?
8. What is exception chaining?
9. What is EAFP?
10. Why avoid bare except?

---

# 🧪 32. Final Self-Test (35 Questions)

> Close the notes and answer these from memory.

```text
1. What is the difference between an error and an exception?
2. What is the difference between SyntaxError and a runtime exception?
3. What is the exception hierarchy?
4. Why should you catch Exception instead of BaseException?
5. When does ValueError occur?
6. When does TypeError occur?
7. What is the difference between IndexError and KeyError?
8. What is FileNotFoundError?
9. What does try / except do?
10. Why catch specific exceptions?
11. How does Python choose an except block?
12. What does else do?
13. What does finally do?
14. What happens if an exception is not handled?
15. What does raise do?
16. What is re-raising?
17. Why create custom exceptions?
18. How should custom exceptions be organized?
19. What is exception propagation?
20. What is exception chaining?
21. What does raise ... from ... do?
22. What is __cause__?
23. What is __context__?
24. What is assert used for?
25. Why should assert not validate user input?
26. What is EAFP?
27. What is LBYL?
28. What are the advantages of EAFP?
29. Why is except Exception: pass dangerous?
30. Why keep try blocks small?
31. When should exceptions be logged?
32. Why translate low-level exceptions?
33. What is ExceptionGroup?
34. What does except* do?
35. In a real project, where should exceptions be detected, translated, logged, and handled?
```

---

# ⚡ 33. Quick Revision

```text
ERROR
→ Broad failure

EXCEPTION
→ Runtime failure

TRY
→ Risky operation

EXCEPT
→ Handle failure

ELSE
→ Success path

FINALLY
→ Cleanup

RAISE
→ Create exception

CUSTOM EXCEPTION
→ Domain failure

CHAINING
→ Preserve cause

ASSERT
→ Internal assumption

EAFP
→ Try first

LBYL
→ Check first

LOGGING
→ Record failure

EXCEPTIONGROUP
→ Multiple failures

BEST PRACTICE
→ Catch only what you understand.
```

---

# 🧠 34. Final Mental Model

```text
Failure
  │
  ├── Syntax Error
  │
  └── Runtime Exception
        │
        ↓
      try
        │
   ┌────┴────┐
   ↓         ↓
except     else
   └────┬────┘
        ↓
     finally
```

---

# ✅ 35. Chapter Completion Checklist

```text
☐ Errors vs Exceptions
☐ Syntax vs Runtime
☐ Exception Hierarchy
☐ Built-in Exceptions
☐ try / except
☐ Multiple Exceptions
☐ else
☐ finally
☐ raise
☐ Re-raise
☐ Custom Exceptions
☐ Exception Chaining
☐ Assertions
☐ EAFP
☐ LBYL
☐ Logging
☐ ExceptionGroup
☐ Best Practices
☐ Real Project Usage
☐ 35 Self-Test Questions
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
07. Revision — Exception Handling
        ↓
08. Standard Library
```

# 🐍 Python Engineering — 06. Modules, Packages & File Handling

> **Purpose:** Build a complete understanding of how Python code is organized, imported, reused, and connected to files and the operating system.
>
> This chapter moves from beginner-level modules and imports to the Python import system, package architecture, filesystem operations, data files, environment variables, and professional project practices.

---

# 🗺️ Chapter Roadmap

```text
06. Modules, Packages & File Handling
│
├── 01. Modules
│   ├── What is a Module?
│   ├── Why Modules?
│   ├── Creating a Module
│   ├── import
│   ├── from ... import
│   ├── import as
│   ├── Module Namespace
│   └── Reusing Code
│
├── 02. Python Entry Points
│   ├── __name__
│   ├── __main__
│   └── if __name__ == "__main__"
│
├── 03. Packages
│   ├── What is a Package?
│   ├── Package Structure
│   ├── __init__.py
│   ├── Nested Packages
│   ├── Absolute Imports
│   └── Relative Imports
│
├── 04. Import System
│   ├── How import Works
│   ├── Module Search Path
│   ├── sys.path
│   ├── sys.modules
│   ├── Import Caching
│   └── Circular Imports
│
├── 05. File Handling
│   ├── File Paths
│   ├── open()
│   ├── File Modes
│   ├── Reading
│   ├── Writing
│   ├── Appending
│   ├── Text vs Binary
│   └── Encoding
│
├── 06. Context Managers
│   ├── with
│   ├── Resource Management
│   └── File Safety
│
├── 07. pathlib
│   ├── Path Objects
│   ├── File Operations
│   ├── Directory Operations
│   └── Cross-Platform Paths
│
├── 08. Data Files
│   ├── CSV
│   ├── JSON
│   └── Pickle
│
├── 09. OS & Environment
│   ├── os
│   ├── os.environ
│   ├── Environment Variables
│   └── Configuration
│
├── 10. Dependencies & Packaging
│   ├── pip
│   ├── Virtual Environments
│   └── pyproject.toml
│
└── 11. Professional Practices
    ├── Project Structure
    ├── Import Organization
    ├── Dependency Boundaries
    ├── Resource Safety
    └── Common Engineering Mistakes
```

---

# 🧠 01. What Is a Module?

**A module is a Python source file containing definitions and executable statements that can be imported and reused by other Python code.**
A module can contain variables, functions, classes, constants, and other module-level definitions.
Instead of putting an entire application into one huge file, modules allow related functionality to be separated into logical units.
Modules are one of the basic mechanisms Python provides for code organization, reuse, and namespace management.

### 📌 Example

Suppose we create:

```text
math_tools.py
```

```python
# Define a reusable function inside this module.
def add(a, b):
    return a + b


# Define another reusable function.
def subtract(a, b):
    return a - b
```

Another file can use it:

```python
# Import the complete module.
import math_tools

# Access functions through the module namespace.
print(math_tools.add(10, 5))
print(math_tools.subtract(10, 5))
```

### 🌍 Real-World Application

Modules are used everywhere in professional Python projects.

For example:

```text
backend/
├── main.py
├── database.py
├── authentication.py
├── users.py
└── payments.py
```

Instead of writing database, authentication, user, and payment logic in one file, each responsibility can be isolated into a module.

### 💼 Project Use

In a backend project, you might have:

```text
database.py
→ database connection and queries

auth.py
→ authentication logic

users.py
→ user-related operations

utils.py
→ reusable helper functions
```

**Tip:** A module should generally have a clear responsibility. Avoid creating a giant `utils.py` containing unrelated functions.

---

# 📦 02. Why Do We Need Modules?

**Modules solve the problem of organizing increasingly large Python programs into smaller, understandable, reusable units.**
They reduce duplication because code written once can be imported from multiple places.
They also create namespaces, which reduce accidental naming conflicts between unrelated parts of a program.
Professional applications rely heavily on modules because maintainability becomes difficult when all logic is placed into a single source file.

### Without modules

```text
main.py
├── database code
├── authentication code
├── user code
├── payment code
├── email code
└── utility code
```

### With modules

```text
project/
├── main.py
├── database.py
├── auth.py
├── users.py
├── payments.py
└── email_service.py
```

### 🎯 Main Benefits

```text
Organization
Reuse
Maintainability
Namespace isolation
Testing
Team collaboration
Separation of responsibilities
```

---

# 📥 03. `import`

**The `import` statement makes a module available to the current module by loading or retrieving it through Python's import system.**
When a module is imported, Python creates or retrieves a module object and binds a name to it in the importing module's namespace.
Using the module name explicitly makes it clear where an imported function or class originates.
This style is often preferred in larger codebases because it reduces ambiguity between similarly named objects.

```python
# Import Python's built-in math module.
import math

# Access sqrt() through the math module namespace.
result = math.sqrt(25)

print(result)
```

### Structure

```text
import module_name
```

### Output

```text
5.0
```

### 💼 Project Application

```python
import database
import authentication
import logging
```

This makes the source of functionality obvious:

```python
database.connect()
authentication.login()
logging.info("Application started")
```

---

# 📤 04. `from ... import`

**`from ... import` imports selected names from a module directly into the current module's namespace.**
It can make frequently used functions shorter to call because the module prefix is no longer required.
However, importing many names directly can make it harder to determine where a name originated.
Use this style deliberately, especially when a project contains many modules with potentially similar names.

```python
# Import only sqrt from the math module.
from math import sqrt

# sqrt() can now be called directly.
print(sqrt(25))
```

### Compare

```python
import math

math.sqrt(25)
```

versus:

```python
from math import sqrt

sqrt(25)
```

### ⚠️ Common Mistake

Avoid unnecessarily broad imports:

```python
from math import *
```

This makes the namespace less explicit and can cause naming conflicts.

---

# 🏷️ 05. `import ... as`

**The `as` keyword allows an imported module or name to be assigned a local alias.**
Aliases are useful when a module has a long name, when a conventional short name exists, or when two names would otherwise conflict.
A good alias improves readability only when it follows an established convention or clearly communicates the intended meaning.
Random aliases should be avoided because they force readers to remember unnecessary naming decisions.

```python
# Import pandas using its conventional alias.
import pandas as pd

# Import numpy using its conventional alias.
import numpy as np
```

Common conventions:

```text
numpy   → np
pandas  → pd
datetime → dt
```

**Tip:** Follow ecosystem conventions instead of inventing personal abbreviations.

---

# 🧭 06. Module Namespace

**A module namespace is the mapping of names defined or imported inside a module to their corresponding objects.**
Each module normally has its own namespace, which helps prevent unrelated variables from colliding automatically.
When you write `module.function`, you are explicitly accessing a name from that module's namespace.
This namespace model is a fundamental reason Python can organize large programs without requiring globally unique names everywhere.

```python
import math

print(math.pi)
print(math.sqrt(16))
```

Here:

```text
math
│
├── pi
├── sqrt
├── sin
├── cos
└── many other names
```

---

# 🧪 07. Creating Your Own Module

Create:

```text
calculator.py
```

```python
# Store a module-level constant.
PI = 3.14159


# Define a reusable addition function.
def add(a, b):
    return a + b


# Define a reusable multiplication function.
def multiply(a, b):
    return a * b
```

Then:

```text
main.py
```

```python
# Import our custom calculator module.
import calculator

# Use functions through the module namespace.
print(calculator.add(10, 20))
print(calculator.multiply(5, 4))

# Access a module-level constant.
print(calculator.PI)
```

### 🌍 Why This Matters

This is the first step toward real project architecture:

```text
One large program
      ↓
Multiple modules
      ↓
Multiple responsibilities
      ↓
Maintainable project
```

---

# 🚪 08. `__name__`

**`__name__` is a special module-level variable that tells Python the name under which the current module is being executed or imported.**
When a file is imported, its `__name__` normally becomes the module's importable name.
When the file is executed directly by Python, its `__name__` becomes `"__main__"`.
This difference allows a single file to behave differently when run directly versus when imported by another module.

```python
print(__name__)
```

If executed directly:

```text
__main__
```

If imported:

```text
module_name
```

---

# 🏁 09. `__main__`

**`__main__` identifies the environment associated with the Python program's direct entry point.**
Python assigns the string `"__main__"` to the `__name__` variable of the module being executed as the main program.
This provides a standard mechanism for distinguishing reusable module definitions from direct execution logic.
It is especially important for command-line programs, testable modules, and reusable Python components.

---

# 🚦 10. `if __name__ == "__main__"`

**`if __name__ == "__main__":` is a standard Python entry-point guard used to run code only when a module is executed directly.**
The guarded code does not execute merely because the module is imported into another module.
This allows one file to contain reusable functions and classes while also providing an optional command-line or demonstration entry point.
It is one of the most important patterns to understand when building reusable Python modules.

```python
# Define reusable application logic.
def main():
    print("Application started")


# Run main() only when this file is executed directly.
if __name__ == "__main__":
    main()
```

### Behaviour

```text
python app.py
    ↓
__name__ == "__main__"
    ↓
main() runs


import app
    ↓
__name__ == "app"
    ↓
main() does not automatically run
```

### 💼 Real Project Use

```text
app/
├── main.py
├── database.py
└── users.py
```

`main.py` can contain the application entry point while the other modules remain reusable.

---

# 📦 11. What Is a Package?

**A package is a structured collection of Python modules organized under a common namespace.**
Packages allow large applications to group related modules into directories rather than keeping every module at the project root.
They make complex projects easier to navigate and allow namespaces to reflect the architecture of the application.
Modern Python supports namespace packages, while traditional packages commonly use an `__init__.py` file.

### Example

```text
my_project/
│
├── main.py
│
└── services/
    ├── __init__.py
    ├── users.py
    └── payments.py
```

Here:

```text
services
→ package

users.py
→ module

payments.py
→ module
```

---

# 🧩 12. `__init__.py`

**`__init__.py` is a special file traditionally used to mark a directory as a regular Python package and to define package initialization behaviour.**
It can be empty, or it can contain package-level variables, imports, functions, and initialization logic.
Modern Python can also recognize namespace packages without an `__init__.py`, but regular packages still commonly use one for explicit structure and package APIs.
The file should not be filled with unnecessary side effects because importing the package executes its top-level code.

```text
services/
├── __init__.py
├── users.py
└── payments.py
```

A minimal `__init__.py` can simply be:

```python
# Package initialization file.
```

---

# 🪆 13. Nested Packages

**A nested package is a package located inside another package, allowing Python projects to represent deeper architectural boundaries.**
Nested packages are useful when an application contains several domains or layers with their own modules.
They allow imports to reflect the logical structure of the project.
However, excessive nesting can make imports unnecessarily complex, so the directory hierarchy should remain meaningful.

```text
project/
│
├── app/
│   ├── __init__.py
│   │
│   ├── users/
│   │   ├── __init__.py
│   │   ├── models.py
│   │   └── services.py
│   │
│   └── payments/
│       ├── __init__.py
│       └── services.py
```

---

# 🌐 14. Absolute Imports

**An absolute import specifies the complete import path from the project's import root or package namespace.**
It makes the origin of an imported module relatively explicit and is generally easier to understand in larger projects.
Absolute imports are especially useful when several packages contain similarly named modules.
They can make code more stable and readable when project boundaries are clear.

```python
from app.users.services import create_user
```

Mental model:

```text
app
 ↓
users
 ↓
services
 ↓
create_user
```

---

# ↩️ 15. Relative Imports

**A relative import specifies a module location relative to the current package.**
It is useful when modules within the same package need to communicate without hard-coding the package's top-level name.
Relative imports use one or more leading dots to move through package levels.
They should be used carefully because they require the code to be executed within the correct package context.

```python
from .models import User
```

Meaning:

```text
.
→ current package
```

Another level:

```python
from ..database import connection
```

Meaning:

```text
..
→ parent package
```

### ⚠️ Running a file that uses relative imports

Running such a file directly fails:

```text
python app/users/services.py

ImportError: attempted relative import with no known parent package
```

Run it as a module from the project root instead, so that Python knows its package:

```bash
python -m app.users.services
```

---

# 🔬 16. How Does `import` Actually Work?

**Python's import system is responsible for locating a module, loading it when necessary, creating a module object, executing its top-level code, and making the resulting module available to the importer.**
The process involves import finders, loaders, module specifications, search paths, and the module cache.
Understanding this explains why a module's top-level code normally runs once during a process and why imports can fail even when a file exists somewhere on the computer.
You do not need to memorize every internal class, but understanding the overall pipeline is important for professional debugging.

```text
import module
     ↓
Check sys.modules
     ↓
Already loaded?
   ↙       ↘
 Yes        No
  ↓          ↓
Reuse     Find module
             ↓
     Create module object
             ↓
    Store in sys.modules
             ↓
   Execute top-level code
             ↓
        Bind the name
```

**Order matters:** the module is stored in `sys.modules` *before* its code runs. That is why a circular import finds a **partially initialized** module instead of looping forever. If execution fails, Python removes the entry again.

---

# 🛣️ 17. `sys.path`

**`sys.path` is the ordered collection of locations Python searches when resolving imports.**
It commonly contains the script directory or relevant execution path, environment-specific locations, standard-library directories, and installed-package locations.
If Python cannot find a requested module in these locations, an import error is raised.
Understanding `sys.path` is extremely useful when a module works in one environment but fails in another.

```python
import sys

# Display the locations Python searches for imports.
for path in sys.path:
    print(path)
```

### 💻 Real-Life Debugging

If you see:

```text
ModuleNotFoundError
```

one possible cause is:

```text
Python cannot find the module
        ↓
Check sys.path
        ↓
Check project working directory
        ↓
Check virtual environment
        ↓
Check package installation
```

**Tip:** Do not blindly modify `sys.path` in application code. Fix the project/package structure or environment when possible.

---

# 🧠 18. `sys.modules`

**`sys.modules` is a dictionary containing modules that have already been loaded into the current Python interpreter process.**
When Python imports a module, the module object is normally stored there so subsequent imports can reuse it.
This caching behaviour helps avoid repeatedly executing the same module's top-level code during the same process.
Inspecting `sys.modules` can be useful when debugging unusual import behaviour.

```python
import sys
import math

print("math" in sys.modules)
```

Typical result:

```text
True
```

---

# ♻️ 19. Import Caching

**Import caching means Python normally reuses an already-loaded module from `sys.modules` instead of executing the module's top-level code again.**
This improves performance and also ensures that repeated imports in the same process generally refer to the same module object.
Changing the source file after it has already been imported does not automatically reload the module in the running process.
Development tools may provide reload mechanisms, but reloading has limitations and should not be confused with a fresh process.

```python
import my_module
import my_module
```

The second import normally reuses the cached module.

---

# 🔄 20. Circular Imports

**A circular import occurs when modules depend on each other directly or indirectly during import.**
For example, `a.py` imports `b.py` while `b.py` imports `a.py`, creating a dependency cycle.
Because modules execute top-level code during import, cycles can produce partially initialized modules and confusing import errors.
The best solution is usually to redesign dependencies, extract shared functionality, or move imports to a narrower scope when appropriate.

```text
a.py
 ↓ imports
b.py
 ↓ imports
a.py
 ↓
Circular dependency
```

### 💼 Engineering Tip

If you repeatedly need:

```python
from a import something
```

inside `b.py`, and:

```python
from b import something
```

inside `a.py`, reconsider the architecture.

Often:

```text
a + b
 ↓
shared.py
```

is cleaner.

---

# 📁 21. File Handling

**File handling is the process of creating, opening, reading, writing, updating, and closing files from a Python program.**
Python provides built-in tools that allow applications to work with text files, binary files, structured data, logs, configuration files, and generated reports.
File operations interact with operating-system resources, so resource management and error handling are important.
Professional code should ensure files are opened with appropriate modes, encodings, and safe lifecycle management.

---

# 📂 22. File Paths

**A file path identifies the location of a file or directory within a filesystem.**
Paths can be absolute, meaning they describe a location from the filesystem root, or relative, meaning they are interpreted from a current working context.
Hard-coding operating-system-specific path separators can make applications less portable.
Python's `pathlib` provides a modern object-oriented approach to constructing and manipulating paths safely.

```text
Absolute:
C:\Users\Alice\project\data.txt

Relative:
data\data.txt
```

---

# 🔓 23. `open()`

**The built-in `open()` function creates a file object connected to a file and allows Python to perform operations such as reading or writing.**
Its parameters control the path, mode, text/binary behaviour, encoding, and other options.
The returned file object manages an underlying operating-system resource.
Because files are resources, using `with` is normally safer than manually opening and closing them.

```python
# Open a text file for reading using UTF-8 encoding.
file = open("notes.txt", "r", encoding="utf-8")

# Read the complete file content.
content = file.read()

# Manually close the file.
file.close()

print(content)
```

---

# 🧾 24. File Modes

**A file mode tells Python what kind of operation the program intends to perform on a file.**
Read mode opens an existing file for reading, write mode creates or replaces content, and append mode adds new content at the end.
Modes can also be combined with binary mode when working with non-text data.
Choosing the wrong mode can accidentally destroy existing data, so file modes should always be deliberate.

| Mode | Meaning |
|---|---|
| `r` | Read |
| `w` | Write and replace existing content |
| `a` | Append |
| `x` | Create a new file; fail if it exists |
| `b` | Binary mode |
| `t` | Text mode |
| `+` | Read and write |

Examples:

```text
rb → read binary
wb → write binary
r+ → read and write
a+ → append and read
```

---

# 📖 25. Reading a File

**Reading a file means retrieving stored file content into the Python program for processing or inspection.**
Python provides methods such as `read()`, `readline()`, and iteration over the file object.
For large files, reading everything into memory may be inefficient, so line-by-line iteration is often preferable.
The correct approach depends on file size, format, and how the data will be processed.

```python
# Open the file safely for reading.
with open("notes.txt", "r", encoding="utf-8") as file:

    # Read the entire file into memory.
    content = file.read()

# Use the content after the file has been safely closed.
print(content)
```

---

# ✍️ 26. Writing a File

**Writing a file means storing new content from a Python program into a file.**
Using write mode can create a new file or replace the existing contents of an existing file.
Because write mode can destroy previous data, it should be used carefully when the existing content matters.
For generated reports, exported data, logs, and application output, writing files is a common practical operation.

```python
# Open the file in write mode.
with open("report.txt", "w", encoding="utf-8") as file:

    # Write new content to the file.
    file.write("Python Engineering Report\n")
    file.write("Status: Completed\n")
```

---

# ➕ 27. Appending to a File

**Appending adds new content to the end of an existing file without replacing its current contents.**
Append mode is useful for logs and other records where previous entries must remain available.
If the file does not exist, append mode can create it.
For structured data, however, blindly appending text may produce invalid formats, so the file format must be considered.

```python
# Open the log file in append mode.
with open("app.log", "a", encoding="utf-8") as file:

    # Add a new log entry without deleting previous entries.
    file.write("Application started\n")
```

---

# 📝 28. Text vs Binary Files

**Text files represent data as characters encoded into bytes using a character encoding such as UTF-8.**
Binary files represent arbitrary bytes and are used for formats such as images, PDFs, audio, executables, and compressed data.
Text mode performs decoding and encoding between bytes and Python strings, while binary mode works directly with bytes.
Choosing the correct mode prevents encoding errors and accidental corruption of binary data.

```text
Text
Python str
   ↕ encoding/decoding
Bytes
   ↓
File


Binary
bytes
   ↕
File
```

---

# 🔤 29. Encoding

**Encoding defines how Unicode text characters are represented as bytes when stored in files or transmitted through byte-oriented systems.**
UTF-8 is the dominant general-purpose encoding for modern Python applications because it can represent Unicode text while remaining compatible with ASCII for common characters.
If the wrong encoding is used while reading or writing, characters may become corrupted or decoding errors may occur.
Explicitly specifying `encoding="utf-8"` for text files makes the program's intent clearer and improves portability.

```python
# Write Unicode text using UTF-8.
with open("message.txt", "w", encoding="utf-8") as file:
    file.write("Hello — Python 🐍")
```

---

# 🧹 30. Context Manager and `with`

**A context manager controls the setup and cleanup of a resource around a block of code.**
The `with` statement ensures that the resource's cleanup logic is executed even when an exception occurs inside the block.
For files, this normally means the file is closed automatically when the `with` block exits.
This pattern is safer and more maintainable than manually remembering to call `close()`.

```python
# The file is automatically closed when this block finishes.
with open("notes.txt", "r", encoding="utf-8") as file:

    # Read the file while the resource is available.
    content = file.read()

print(content)
```

### Mental Model

```text
Enter context
     ↓
Acquire resource
     ↓
Use resource
     ↓
Exception or normal exit
     ↓
Cleanup
```

---

# 🧯 31. Why `with` Is Better for Files

Without `with`:

```python
file = open("data.txt", "r", encoding="utf-8")

try:
    content = file.read()
finally:
    file.close()
```

With `with`:

```python
with open("data.txt", "r", encoding="utf-8") as file:
    content = file.read()
```

The second version is:

```text
Shorter
Safer
Easier to read
Harder to forget cleanup
```

---

# 🛣️ 32. `pathlib`

**`pathlib` provides an object-oriented API for representing and manipulating filesystem paths.**
Instead of manually concatenating strings with operating-system-specific separators, developers can use `Path` objects and their methods.
This improves readability and portability across Windows, Linux, and macOS.
For modern Python applications, `pathlib` is generally preferable to manually constructing filesystem paths with string operations.

```python
from pathlib import Path

# Create a path relative to the current project.
path = Path("data") / "users.json"

print(path)
```

---

# 📍 33. Absolute vs Relative Paths

**An absolute path identifies a location independently of the current working directory, while a relative path depends on the context from which it is interpreted.**
Relative paths are usually more portable inside projects because they avoid hard-coding a developer's personal filesystem layout.
Absolute paths are useful when the application must refer to a specific system location or when debugging filesystem problems.
Professional applications should avoid embedding personal machine-specific paths directly into source code.

```python
from pathlib import Path

# Relative path.
relative_path = Path("data/users.json")

# Absolute path based on the current location.
absolute_path = relative_path.resolve()
```

---

# 📂 34. Creating Directories with `pathlib`

**`pathlib.Path` provides methods for creating directories and working with filesystem structure without manually constructing shell commands.**
This allows Python programs to prepare required directories before generating files.
The `parents=True` option can create missing parent directories, while `exist_ok=True` avoids failure when the directory already exists.
This is useful for application data directories, generated reports, logs, caches, and project outputs.

```python
from pathlib import Path

# Create the output directory and any missing parent directories.
output_dir = Path("output")
output_dir.mkdir(parents=True, exist_ok=True)
```

---

# 🔍 35. Checking Files and Directories

```python
from pathlib import Path

path = Path("data/users.json")

# Check whether the path exists.
print(path.exists())

# Check whether it represents a file.
print(path.is_file())

# Check whether it represents a directory.
print(path.is_dir())
```

### 💼 Real-World Use

Before loading configuration:

```text
Does config file exist?
        ↓
Yes → load it
No  → create default / report configuration error
```

---

# 📄 36. Reading and Writing with `pathlib`

```python
from pathlib import Path

file_path = Path("notes.txt")

# Write text to the file using UTF-8.
file_path.write_text(
    "Python Engineering\n",
    encoding="utf-8"
)

# Read the text back from the file.
content = file_path.read_text(encoding="utf-8")

print(content)
```

This is convenient for simple text files.

For more complex resource handling, `open()` with `with` remains useful.

---

# 📊 37. CSV Files

**CSV (Comma-Separated Values) is a simple tabular data format where records are represented as rows and fields are separated by a delimiter.**
CSV is widely used for exchanging structured data between spreadsheets, scripts, databases, and business applications.
Python's built-in `csv` module provides readers and writers that correctly handle quoting and delimiters better than manually splitting strings.
CSV is useful for simple tabular data but does not naturally represent nested structures like JSON.

```python
import csv

# Write structured rows to a CSV file.
with open("students.csv", "w", newline="", encoding="utf-8") as file:

    # Create a CSV writer.
    writer = csv.writer(file)

    # Write the header row.
    writer.writerow(["name", "age"])

    # Write student records.
    writer.writerow(["Alice", 21])
    writer.writerow(["Bob", 22])
```

### Reading CSV

`csv.DictReader` returns each row as a dictionary that uses the header row as keys.

```python
import csv

with open("students.csv", "r", newline="", encoding="utf-8") as file:

    for row in csv.DictReader(file):

        # Every CSV value is read as a string, so convert numbers yourself.
        print(row["name"], int(row["age"]) + 1)
```

Output:

```text
Alice 22
Bob 23
```

---

# 🧾 38. JSON

**JSON (JavaScript Object Notation) is a text-based data interchange format commonly used for APIs, configuration files, and structured application data.**
Python's `json` module converts compatible Python objects into JSON and converts JSON data back into Python objects.
JSON naturally represents dictionaries, lists, strings, numbers, booleans, and null-like values.
It is usually preferred over custom text formats when structured data needs to be readable and interoperable across systems.

```python
import json

data = {
    "name": "Alice",
    "age": 21,
    "skills": ["Python", "SQL"]
}

# Save Python data as JSON.
with open("student.json", "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4)
```

Read it:

```python
# Load JSON data back into Python.
with open("student.json", "r", encoding="utf-8") as file:
    data = json.load(file)

print(data)
```

### What JSON does not preserve

```python
import json

print(json.loads(json.dumps({"point": (1, 2), 5: "five"})))
print(json.dumps({"city": "ঢাকা"}))
print(json.dumps({"city": "ঢাকা"}, ensure_ascii=False))
```

Output:

```text
{'point': [1, 2], '5': 'five'}
{"city": "\u09a2\u09be\u0995\u09be"}
{"city": "ঢাকা"}
```

- Tuples come back as **lists**, and non-string keys come back as **strings**.
- Sets and `datetime` objects raise `TypeError` unless you convert them first.
- Use `ensure_ascii=False` to keep non-English text readable.

---

# 🥒 39. Pickle

**Pickle is a Python-specific serialization mechanism that converts many Python objects into a byte representation that can later be reconstructed.**
It can handle Python-specific object structures that JSON cannot represent directly.
Pickle data should not be treated as a safe interchange format because unpickling untrusted data can execute arbitrary code.
Use pickle only when the source is trusted and Python-specific serialization is genuinely appropriate.

```python
import pickle

data = {"name": "Alice", "scores": [90, 95]}

# Serialize trusted Python data into a binary file.
with open("data.pkl", "wb") as file:
    pickle.dump(data, file)
```

### 🚨 Security Rule

```text
Never unpickle untrusted data.
```

For APIs and general data exchange:

```text
Prefer JSON or another safe serialization format.
```

---

# 🖥️ 40. The `os` Module

**The `os` module provides interfaces for interacting with operating-system functionality from Python.**
It exposes operations related to environment variables, processes, filesystem information, and platform-dependent behaviour.
Although `pathlib` is usually preferred for modern path manipulation, `os` remains important for environment and operating-system integration.
Many production applications use `os` together with `pathlib`, configuration libraries, and process-management tools.

```python
import os

# Read the current working directory.
print(os.getcwd())
```

---

# 🌱 41. Environment Variables

**Environment variables are external key-value settings provided by the operating system or execution environment to a process.**
They allow configuration such as API endpoints, credentials, feature flags, and deployment-specific settings to remain outside the source code.
This is especially important when the same application runs across development, testing, staging, and production environments.
Sensitive values such as passwords and API keys should not normally be hard-coded into source files or committed to Git.

```python
import os

# Read an environment variable.
api_key = os.environ.get("API_KEY")

print(api_key)
```

### 💼 Real-World Example

```text
Development
API_URL=http://localhost:8000

Production
API_URL=https://api.example.com
```

Same Python code:

```python
api_url = os.environ.get("API_URL")
```

Different environment:

```text
Different configuration
+
Same application code
```

---

# 🔐 42. Secrets and Configuration

**Application configuration should be separated from source code when values vary between environments or contain sensitive information.**
Environment variables are commonly used for secrets such as API keys, database credentials, and deployment-specific URLs.
A `.env` file can be useful during local development when used with an appropriate configuration library, but it should normally be excluded from version control.
Production secret management should use the secret-management facilities provided by the deployment platform or infrastructure.

### ❌ Avoid

```python
API_KEY = "my-real-secret-key"
```

### ✅ Prefer

```python
import os

API_KEY = os.environ["API_KEY"]
```

---

# 🧩 43. Configuration Files

**A configuration file stores application settings outside the program's core logic so behaviour can be changed without rewriting source code.**
Common formats include JSON, TOML, YAML, and environment-based configuration depending on the project requirements.
Configuration should be loaded at a controlled boundary and validated before the rest of the application relies on it.
Separating configuration from business logic improves deployment flexibility and maintainability.

```text
Application
│
├── Business Logic
│
└── Configuration
      ├── Development
      ├── Testing
      └── Production
```

---

# 🧱 44. Project Structure

A professional Python application might evolve into:

```text
my_project/
│
├── README.md
├── pyproject.toml
├── .gitignore
│
├── src/
│   └── my_app/
│       ├── __init__.py
│       ├── main.py
│       │
│       ├── models/
│       │   ├── __init__.py
│       │   └── user.py
│       │
│       ├── services/
│       │   ├── __init__.py
│       │   ├── auth.py
│       │   └── payment.py
│       │
│       ├── database/
│       │   ├── __init__.py
│       │   └── connection.py
│       │
│       └── utils/
│           ├── __init__.py
│           └── helpers.py
│
└── tests/
    ├── test_auth.py
    └── test_payment.py
```

### 🧠 Architectural Idea

```text
main
 ↓
services
 ↓
models / database
```

The exact structure depends on the project. The goal is not to create folders for the sake of creating folders; the goal is to create meaningful boundaries.

---

# 🧭 45. Import Organization

A common import structure is:

```python
# 1. Standard library imports
import os
import json
from pathlib import Path

# 2. Third-party imports
import requests

# 3. Local application imports
from my_app.services.auth import authenticate
from my_app.models.user import User
```

### Why?

This makes dependencies easier to identify and keeps imports predictable.

```text
Standard Library
      ↓
Third Party
      ↓
Local Application
```

---

# 📦 46. `pip` and Dependency Installation

**`pip` is Python's standard tool for installing third-party packages, by default from the Python Package Index (PyPI).**
Running it as `python -m pip` guarantees that packages go into the environment of the `python` you are actually using.
Projects record their dependencies in a file so that other people and servers can recreate the same setup.

```bash
python -m pip install requests            # install the latest version
python -m pip install "requests>=2.31,<3" # install within a version range
python -m pip list                        # show installed packages
python -m pip uninstall requests          # remove a package
```

### Sharing dependencies

```bash
python -m pip freeze > requirements.txt
python -m pip install -r requirements.txt
```

`pip freeze` records the exact version of **every** installed package, so run it inside a virtual environment.

### 🚨 Security Rule

Check the package name before installing. Attackers publish packages with names that look almost like popular ones, and installing a package can run its code.

---

# 🏝️ 47. Virtual Environments

**A virtual environment is an isolated Python environment with its own installed packages.**
Without one, every project shares the same packages, and two projects that need different versions of a library will conflict.
Create one environment per project, and never commit it to Git because it can always be recreated.

```bash
python -m venv .venv
```

Activate it:

| System | Command |
|---|---|
| Windows PowerShell | `.venv\Scripts\Activate.ps1` |
| Windows CMD | `.venv\Scripts\activate.bat` |
| Linux / macOS | `source .venv/bin/activate` |

Leave it with `deactivate`.

### Check which environment is active

```python
import sys

print(sys.executable)                    # path of the running interpreter
print(sys.prefix != sys.base_prefix)     # True inside a virtual environment
```

### 💼 Typical Workflow

```text
Create .venv
     ↓
Activate it
     ↓
Install dependencies
     ↓
Record dependencies
     ↓
Add .venv/ to .gitignore
```

---

# 🎁 48. Python Packaging Basics

**Packaging means describing a project in a standard way so that tools can build it and install it.**
The modern standard is a `pyproject.toml` file in the project root.

```text
my_project/
├── pyproject.toml
├── README.md
├── src/
│   └── my_app/
│       ├── __init__.py
│       └── main.py
└── tests/
```

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "my-app"
version = "0.1.0"
requires-python = ">=3.11"
dependencies = ["requests>=2.31"]
```

Install the project in **editable** mode during development, so that code changes take effect without reinstalling:

```bash
python -m pip install -e .
```

### requirements.txt vs pyproject.toml

| File | Purpose |
|---|---|
| `pyproject.toml` | Describes the project and the dependencies it needs |
| `requirements.txt` | A plain list of packages to install, often with exact versions |

**Note:** The *distribution* name (`my-app`) and the *import* name (`my_app`) can differ.

---

# 🧪 49. Module Design Best Practices

```text
✅ Keep modules focused.
✅ Give modules meaningful names.
✅ Avoid unnecessary global state.
✅ Keep import dependencies simple.
✅ Prefer explicit imports.
✅ Avoid wildcard imports.
✅ Avoid circular dependencies.
✅ Keep side effects out of import-time code.
✅ Use __main__ for direct execution logic.
```

---

# ⚠️ 50. Common Module and Package Mistakes

```text
❌ Naming your file random.py when importing the standard random module
❌ Naming a file json.py and then trying to import json
❌ Using from module import * everywhere
❌ Creating circular imports
❌ Putting too much executable code at module level
❌ Modifying sys.path randomly
❌ Mixing package and script execution assumptions
❌ Creating deeply nested packages without architectural need
```

---

# ⚠️ 51. Common File Handling Mistakes

```text
❌ Forgetting to close files
❌ Not using with for resource management
❌ Using w when you intended a
❌ Reading huge files completely into memory
❌ Ignoring encoding
❌ Treating binary files as text
❌ Building paths with hard-coded separators
❌ Hard-coding personal absolute paths
❌ Trusting untrusted pickle data
❌ Writing secrets directly into source code
```

---

# 💻 52. Where Will I Use These Concepts?

| Concept | Real Project Use |
|---|---|
| Modules | Separate application responsibilities |
| Packages | Organize large codebases |
| `import` | Reuse functionality |
| `__main__` | Application/CLI entry point |
| `sys.path` | Diagnose import problems |
| `sys.modules` | Understand import caching |
| `open()` | Work with files |
| `with` | Safely manage resources |
| `pathlib` | Cross-platform filesystem operations |
| CSV | Tabular data exchange |
| JSON | APIs and structured configuration |
| Pickle | Trusted Python-specific serialization |
| `os` | Operating-system integration |
| Environment variables | Deployment configuration and secrets |

---

# 🧑‍💻 53. Laptop-Level Practical Applications

These concepts are not only for backend development.

You can use Python to:

```text
📁 Create project folders
📄 Rename files
🔍 Search directories
📊 Process CSV files
🧾 Generate JSON reports
📝 Read and write notes
📦 Organize downloaded files
🗂️ Batch-process folders
💾 Create backups
📜 Generate logs
⚙️ Read environment configuration
```

Example:

```python
from pathlib import Path

# Locate the current working directory.
current_dir = Path.cwd()

# Display all Python files in the current directory.
for file in current_dir.glob("*.py"):
    print(file)
```

---

# 🧠 54. Import vs File System

Do not confuse these two concepts:

```text
File System
→ Where the file physically exists.

Import System
→ How Python finds and loads that file as a module.
```

For example:

```text
project/
└── tools.py
```

The file exists physically.

But:

```python
import tools
```

only works when Python's import system can resolve `tools` through its search path and package context.

This distinction is extremely useful when debugging `ModuleNotFoundError`.

---

# 🔬 55. Import Mental Model

```text
You write:

import tools
      │
      ↓
Python checks sys.modules
      │
      ├── Found → reuse module
      │
      └── Not found
             ↓
       Search sys.path
             ↓
       Find module/package
             ↓
      Create module object
             ↓
      Store in sys.modules
             ↓
     Execute top-level code
             ↓
        Bind the name
```

This is the core mental model to remember.

---

# 🧠 56. File Handling Mental Model

```text
Path
 ↓
Open
 ↓
Choose mode
 ↓
Choose encoding if text
 ↓
Read / Write
 ↓
Flush / Close
 ↓
Resource released
```

Using `with`:

```text
with open(...)
       ↓
Acquire resource
       ↓
Use resource
       ↓
Automatic cleanup
```

---

# 🏆 57. Professional Engineering Perspective

When writing production Python, think beyond:

```python
open("file.txt")
```

Ask:

```text
Where is the file?

Is the path portable?

Does the file exist?

What encoding is expected?

Could the operation fail?

What happens if an exception occurs?

Could the file be very large?

Should this be streamed?

Is the data trusted?

Should configuration be external?

Should this logic belong in another module?

Can another environment run this code?
```

This is the difference between simply knowing Python syntax and engineering with Python.

---

# 🧪 58. Complete Practical Example

```python
# Import standard-library modules required by this example.
import json
from pathlib import Path


# Create a project data directory relative to the current project.
# Using pathlib keeps path handling readable and cross-platform.
data_dir = Path("data")
data_dir.mkdir(parents=True, exist_ok=True)


# Build the path for our JSON data file.
students_file = data_dir / "students.json"


# Prepare structured Python data.
# A list of dictionaries maps naturally to JSON.
students = [
    {
        "name": "Alice",
        "age": 21,
        "skills": ["Python", "SQL"],
    },
    {
        "name": "Bob",
        "age": 22,
        "skills": ["Python", "Git"],
    },
]


# Write the Python data into a JSON file.
# The with statement automatically closes the file after writing.
with students_file.open("w", encoding="utf-8") as file:

    # Convert Python objects into readable JSON.
    json.dump(students, file, indent=4)


# Read the JSON file back into Python.
# The same with pattern safely manages the file resource.
with students_file.open("r", encoding="utf-8") as file:

    # Convert JSON data back into Python objects.
    loaded_students = json.load(file)


# Display the loaded data.
print("Loaded students:")

for student in loaded_students:

    # Access dictionary fields from each student record.
    print(
        f"{student['name']} - "
        f"{student['age']} - "
        f"{', '.join(student['skills'])}"
    )


# Demonstrate a simple reusable function.
# Keeping functionality inside functions/modules helps prevent
# large amounts of executable logic from running during imports.
def count_students(records):
    """Return the number of student records."""
    return len(records)


# Use the function with the loaded data.
print(f"Total students: {count_students(loaded_students)}")


# This entry-point guard is useful when the file becomes a reusable module.
# Code inside this block runs only when this file is executed directly.
if __name__ == "__main__":
    print("Student data processing completed.")
```

### 🔍 What This Example Demonstrates

```text
Path
 ↓
pathlib.Path

Directory creation
 ↓
mkdir()

Structured data
 ↓
list + dictionaries

Serialization
 ↓
json.dump()

Deserialization
 ↓
json.load()

File resource management
 ↓
with

Reusable behaviour
 ↓
function

Direct execution control
 ↓
if __name__ == "__main__"
```

### 🌍 Real Project Scenario

The same pattern appears in:

```text
Backend application
       ↓
Read configuration
       ↓
Load JSON / CSV data
       ↓
Process records
       ↓
Generate output
       ↓
Save result
       ↓
Log operation
```

For a real production application, the data layer would usually be replaced or extended with a database, API, object storage, or another persistent system.

---



# 🧪 59. Self-Test Questions

Before considering Modules, Packages & File Handling complete, explain each of these without looking at the notes:

```text
1. What is a Python module, and why do we need modules?

2. What can a Python module contain?

3. What is the difference between `import module` and
   `from module import name`?

4. What does `import ... as` do, and why is it useful?

5. What is a module namespace, and why is it important?

6. What is `__name__`, and what value does it have when a file is
   executed directly?

7. Why do we use `if __name__ == "__main__"`?

8. What is a Python package, and why do we need packages?

9. What is the purpose of `__init__.py`?

10. What is the difference between an absolute import and a
    relative import?

11. How does Python find a module when we write `import module`?

12. What is `sys.path`, and why can it cause `ModuleNotFoundError`?

13. What is `sys.modules`, and why does Python cache imported modules?

14. What is a circular import, why is it problematic, and how can
    it be avoided?

15. What is a file path, and what is the difference between an
    absolute path and a relative path?

16. What does the `open()` function do?

17. What are the most important file modes in Python, and what is
    the difference between `r`, `w`, `a`, and `x`?

18. Why can using `w` mode accidentally destroy existing data?

19. What is the difference between text mode and binary mode?

20. What is encoding, and why is UTF-8 commonly used?

21. What is the difference between `str` and `bytes` when working
    with files?

22. Why is `with open(...)` preferred over manually opening and
    closing a file?

23. What is a context manager, and how does it help with resource
    management?

24. What is `pathlib`, and why is it generally preferred over
    manually constructing file paths with strings?

25. What are `Path.cwd()`, `exists()`, `is_file()`, `is_dir()`,
    `mkdir()`, and `glob()` used for?

26. What is CSV, and when would you use CSV in a real project?

27. Why should Python's `csv` module be preferred over manually
    splitting CSV lines?

28. What is JSON, and why is it commonly used in APIs and
    configuration files?

29. What is the difference between `json.dump()` and `json.load()`?

30. What is serialization and deserialization?

31. What is Pickle, when can it be useful, and why should untrusted
    Pickle data never be loaded?

32. What are environment variables, and why are they important for
    real-world applications?

33. Why should API keys, passwords, and other secrets not be
    hard-coded in Python source code?

34. How do modules, packages, pathlib, file handling, JSON/CSV, and
    environment variables work together in a real Python project?

35. If you were starting a professional Python project today, how
    would you organize its modules, packages, files, configuration,
    and entry point — and why?

```

# 🎤 60. Interview Perspective

### What is a module?

A Python source file that provides a namespace containing reusable definitions and executable code.

### What is a package?

A structured namespace used to organize related Python modules.

### What is `__name__`?

A special module variable describing the name under which the current module is executing or imported.

### Why use `if __name__ == "__main__"`?

To execute entry-point code only when the module is run directly.

### What is `sys.path`?

The ordered collection of locations Python searches for imports.

### What is `sys.modules`?

The cache of modules already loaded by the current Python interpreter.

### Why can circular imports be problematic?

Because modules execute during import and may observe each other in partially initialized states.

### Why use `with open(...)`?

To ensure the file resource is properly cleaned up even if an exception occurs.

### Difference between `r`, `w`, and `a`?

```text
r → read
w → write/replace
a → append
```

### Why specify UTF-8?

To make text encoding explicit and reduce cross-platform character-handling problems.

### JSON vs Pickle?

```text
JSON
→ portable, human-readable, safer for interchange

Pickle
→ Python-specific, can serialize more Python objects,
  but unsafe with untrusted input
```

### Why use `pathlib`?

It provides an expressive, object-oriented, cross-platform API for filesystem paths.

---

# ⚡ 61. Quick Revision

```text
MODULE
→ One Python source file containing reusable definitions.

PACKAGE
→ Organized namespace containing related modules.

IMPORT
→ Load/retrieve a module or selected names.

__name__
→ Current module execution/import identity.

__main__
→ Name used by the directly executed module.

if __name__ == "__main__"
→ Direct-entry-point guard.

sys.path
→ Import search locations.

sys.modules
→ Loaded-module cache.

open()
→ Open a file resource.

r
→ Read.

w
→ Write/replace.

a
→ Append.

b
→ Binary.

encoding
→ Converts between text characters and bytes.

with
→ Safe resource-management context.

pathlib
→ Modern filesystem path API.

CSV
→ Simple tabular interchange format.

JSON
→ Structured, portable text data format.

Pickle
→ Python-specific serialization; never trust untrusted pickle data.

os
→ Operating-system integration.

Environment Variables
→ External runtime configuration and secrets.

Absolute Import
→ Full package/module path.

Relative Import
→ Import relative to current package.

Circular Import
→ Dependency cycle between modules/packages.
```

---

# 🧭 62. Final Mental Model

```text
PYTHON CODE ORGANIZATION
│
├── Module
│      ↓
│   Reusable .py file
│
├── Package
│      ↓
│   Group of related modules
│
└── Import System
       ↓
   Finds + loads + caches modules


PYTHON FILE SYSTEM
│
├── open()
│      ↓
│   File resource
│
├── with
│      ↓
│   Safe lifecycle
│
├── pathlib
│      ↓
│   Path management
│
└── Data Formats
       ├── CSV
       ├── JSON
       └── Pickle


APPLICATION CONFIGURATION
│
├── Environment Variables
├── Configuration Files
└── Secrets Management
```

---

# ✅ 63. Mastery Checklist

```text
MODULES
☐ Understand modules
☐ Create custom modules
☐ import
☐ from ... import
☐ import as
☐ Module namespaces
☐ Module-level code

ENTRY POINTS
☐ __name__
☐ __main__
☐ if __name__ == "__main__"

PACKAGES
☐ Packages
☐ __init__.py
☐ Nested packages
☐ Absolute imports
☐ Relative imports

IMPORT SYSTEM
☐ How import works
☐ sys.path
☐ sys.modules
☐ Import caching
☐ Circular imports

FILE HANDLING
☐ Paths
☐ open()
☐ r
☐ w
☐ a
☐ x
☐ b
☐ +
☐ read()
☐ readline()
☐ Iteration
☐ write()
☐ Encoding

RESOURCE MANAGEMENT
☐ with
☐ Context managers
☐ Automatic cleanup

PATHLIB
☐ Path
☐ cwd()
☐ resolve()
☐ exists()
☐ is_file()
☐ is_dir()
☐ mkdir()
☐ glob()
☐ read_text()
☐ write_text()

DATA
☐ CSV
☐ JSON
☐ Pickle
☐ Serialization
☐ Deserialization

SYSTEM & CONFIGURATION
☐ os
☐ os.environ
☐ Environment variables
☐ Configuration files
☐ Secrets handling

DEPENDENCIES
☐ pip
☐ requirements.txt
☐ Virtual environments
☐ pyproject.toml

PROFESSIONAL
☐ Project structure
☐ Import organization
☐ Dependency boundaries
☐ Avoid circular dependencies
☐ Safe file handling
☐ Cross-platform paths
☐ Resource management
☐ Production configuration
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
```

> **Detailed learning:** `06_Modules_Packages_Files.md`
>
> **Next revision:** `06_Revision_Modules_Packages_Files.md`
>
> **Next chapter:** `07_Exception_Handling.md`

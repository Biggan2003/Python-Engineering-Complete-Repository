# 🐍 Python Engineering — 20. Revision: Professional Python Project Structure

> **Purpose:** Quick but concept-rich revision of project layout, dependencies, and repository files.
>
> Read this file after completing `20_Project_Structure.md`.
>
> **Rule:** Understand the concept first, then scan the code.

---

# 🧭 Complete Mental Map

```text
Project Structure
│
├── Script
├── Modules
├── Packages
├── src/ Layout
├── Layers
├── Configuration
├── Logging
├── Tests
├── Entry Points
├── Dependencies
│   ├── requirements.txt
│   ├── pyproject.toml
│   └── Lock File
│
└── Repository Files
    ├── .gitignore
    ├── README
    ├── Docker
    └── CI
```

---

# 📏 01. Choose by Size

| Project | Structure |
|---|---|
| Small task | One script with `main()` |
| Several tasks | Modules |
| Application or library | `src/` package + tests |

---

# 📄 02. Script Template

```python
import argparse


def greet(name: str) -> str:          # pure logic
    return f"Hello, {name}"


def main(argv=None) -> int:           # interface
    parser = argparse.ArgumentParser()
    parser.add_argument("name")
    args = parser.parse_args(argv)
    print(greet(args.name))
    return 0


if __name__ == "__main__":
    main(["Alice"])                   # real script: raise SystemExit(main())
```

Output:

```text
Hello, Alice
```

---

# 🗂️ 03. Standard Layout

```text
project/
├── pyproject.toml
├── README.md
├── .gitignore
├── .env.example
├── src/
│   └── my_package/
│       ├── __init__.py
│       ├── __main__.py
│       ├── cli.py
│       ├── settings.py
│       ├── domain/
│       ├── application/
│       └── infrastructure/
└── tests/
    ├── conftest.py
    ├── unit/
    └── integration/
```

**Why `src/`?** Tests use the installed package, not accidental files from the working directory.

---

# 🏛️ 04. Layers

```text
Interface       → CLI, web routes
Application     → use cases
Domain          → business rules, no technical imports
Infrastructure  → database, APIs, files

Dependencies point toward the domain.
Everything is connected in the entry point (composition root).
```

---

# ⚙️ 05. Configuration & Logging

```text
Settings → one module reads the environment, validates at start-up
Logging  → modules use getLogger(__name__); the entry point configures once
.env     → local, ignored          .env.example → committed
Package data → importlib.resources, not relative paths
```

---

# 📚 06. Dependencies

| File | Contains |
|---|---|
| `pyproject.toml` | Metadata, version ranges, tool settings |
| `requirements.txt` / lock file | Exact versions |

```text
==2.32.3   exact
>=2.31,<3  range
~=2.31     >=2.31 and <3

Application → lock exact versions
Library     → allow ranges
```

```bash
python -m venv .venv
python -m pip install -e ".[dev]"
```

---

# 🧾 07. Minimal `pyproject.toml`

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "my-package"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = ["requests>=2.31,<3"]

[project.optional-dependencies]
dev = ["pytest", "ruff"]

[project.scripts]
my-command = "my_package.cli:main"
```

---

# 🙈 08. `.gitignore` Essentials

```text
.venv/   __pycache__/   .env   *.db   dist/   .pytest_cache/
```

Already tracked? `git rm --cached file`. A leaked secret must also be revoked.

---

# 📘 09. README Sections

```text
What it does · Requirements · Setup · Usage · Configuration · Development
```

---

# 🤖 10. CI Checks

```text
format check → lint → types → tests
```

---

# 🚫 11. Common Mistakes

```text
❌ Enterprise structure for a small script
❌ sys.path tricks
❌ Work at import time
❌ Business logic in routes or the CLI
❌ os.environ everywhere
❌ Circular imports
❌ Committed .env or .venv
```

---

# 🎤 12. Interview Quick Fire

```text
Q: Why the src/ layout?
A: To test the package as users install it.

Q: Where is business logic?
A: In the domain, independent of frameworks.

Q: pyproject.toml or requirements.txt?
A: Project description, or exact versions to install.

Q: How do you solve a circular import?
A: Move the shared part to a lower-level module.

Q: What is an editable install?
A: The environment uses your source files directly.
```

---

# 🧪 13. Final Self-Test

```text
1. Choose a structure for three project sizes.

2. Write the script template from memory.

3. Draw the src/ layout.

4. Explain the four layers.

5. What may the domain import?

6. Where are objects connected?

7. Where are environment variables read?

8. Who configures logging?

9. How do you find the test for a module?

10. Explain ==, >=, and ~=.

11. Why do applications lock versions and libraries not?

12. Name the main tables in pyproject.toml.

13. What does [project.scripts] create?

14. Name eight entries for .gitignore.

15. What must a README contain?

16. Which checks run in CI?
```

---

# ⚡ 14. One-Minute Revision

```text
SMALL
→ One script

GROWING
→ Modules

REAL PROJECT
→ src/ + tests + pyproject.toml

DOMAIN
→ No technical details

ENTRY POINT
→ Connect everything

LOCK
→ Repeatable installation
```

---

# ✅ 15. Chapter Completion Checklist

```text
PROJECT STRUCTURE
☐ Script template
☐ Modules and packages
☐ src/ layout
☐ Layers
☐ Settings
☐ Logging setup
☐ Tests
☐ Entry points
☐ Dependencies
☐ pyproject.toml
☐ .gitignore
☐ README
☐ CI
```

---

# 🚀 Next Chapter

```text
18. Python for Data Engineering
        ↓
19. Python for AI & Machine Learning
        ↓
20. Professional Python Project Structure
        ↓
20. Revision — Professional Python Project Structure
        ↓
21. Python Interview Revision
```

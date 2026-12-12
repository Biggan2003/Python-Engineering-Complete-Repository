# 🗺️ Python Engineering — Roadmap

> **Purpose:** One page to see the whole path, open any chapter, and know what is already written.

---

# 📚 Chapters

| # | Chapter | Full notes | Revision | Status |
|---|---|---|---|---|
| 01 | Python Foundation | [Read](../01_PYTHON_FOUNDATION/01_Python_Foundation.md) | [Revise](../01_PYTHON_FOUNDATION/01_Revision_Python_Foundation.md) | ✅ Written |
| 02 | Core Python | [Read](../02_CORE_PYTHON/02_Core_Python.md) | [Revise](../02_CORE_PYTHON/02_Revision_Core_Python.md) | ✅ Written |
| 03 | Python Data Structures | [Read](../03_DATA_STRUCTURES/03_Data_Structures.md) | [Revise](../03_DATA_STRUCTURES/03_Revision_Data_Structures.md) | ✅ Written |
| 04 | Functions | [Read](../04_FUNCTIONS/04_Functions.md) | [Revise](../04_FUNCTIONS/04_Revision_Functions.md) | ✅ Written |
| 05 | Object-Oriented Programming | [Read](../05_OOP/05_OOP.md) | [Revise](../05_OOP/05_Revision_OOP.md) | ✅ Written |
| 06 | Modules, Packages & File Handling | [Read](../06_MODULES_PACKAGES_FILES/06_Modules_Packages_Files.md) | [Revise](../06_MODULES_PACKAGES_FILES/06_Revision_Modules_Packages_Files.md) | ✅ Written |
| 07 | Exception Handling | [Read](../07_EXCEPTION_HANDLING/07_Exception_Handling.md) | [Revise](../07_EXCEPTION_HANDLING/07_Revision_Exception_Handling.md) | ✅ Written |
| 08 | Python Standard Library | [Read](../08_STANDARD_LIBRARY/08_Standard_Library.md) | [Revise](../08_STANDARD_LIBRARY/08_Revision_Standard_Library.md) | ✅ Written |
| 09 | Functional Python | [Read](../09_FUNCTIONAL_PYTHON/09_Functional_Python.md) | [Revise](../09_FUNCTIONAL_PYTHON/09_Revision_Functional_Python.md) | ✅ Written |
| 10 | Iterators, Generators & Decorators | [Read](../10_ITERATORS_GENERATORS_DECORATORS/10_Iterators_Generators_Decorators.md) | [Revise](../10_ITERATORS_GENERATORS_DECORATORS/10_Revision_Iterators_Generators_Decorators.md) | ✅ Written |
| 11 | Memory Management & Python Internals | [Read](../11_MEMORY_PYTHON_INTERNALS/11_Memory_Python_Internals.md) | [Revise](../11_MEMORY_PYTHON_INTERNALS/11_Revision_Memory_Python_Internals.md) | ✅ Written |
| 12 | Modern Python Features | [Read](../12_MODERN_PYTHON/12_Modern_Python.md) | [Revise](../12_MODERN_PYTHON/12_Revision_Modern_Python.md) | ✅ Written |
| 13 | Context Managers | [Read](../13_CONTEXT_MANAGERS/13_Context_Managers.md) | [Revise](../13_CONTEXT_MANAGERS/13_Revision_Context_Managers.md) | ✅ Written |
| 14 | Concurrency & Asynchronous Python | [Read](../14_CONCURRENCY_ASYNC/14_Concurrency_Async.md) | [Revise](../14_CONCURRENCY_ASYNC/14_Revision_Concurrency_Async.md) | ✅ Written |
| 15 | Database & API Programming | [Read](../15_DATABASE_API/15_Database_API.md) | [Revise](../15_DATABASE_API/15_Revision_Database_API.md) | ✅ Written |
| 16 | Testing & Debugging | [Read](../16_TESTING_DEBUGGING/16_Testing_Debugging.md) | [Revise](../16_TESTING_DEBUGGING/16_Revision_Testing_Debugging.md) | ✅ Written |
| 17 | Professional Python Engineering | [Read](../17_PROFESSIONAL_PYTHON/17_Professional_Python.md) | [Revise](../17_PROFESSIONAL_PYTHON/17_Revision_Professional_Python.md) | ✅ Written |
| 18 | Python for Data Engineering | [Read](../18_DATA_ENGINEERING_PYTHON/18_Data_Engineering_Python.md) | [Revise](../18_DATA_ENGINEERING_PYTHON/18_Revision_Data_Engineering_Python.md) | ✅ Written |
| 19 | Python for AI & Machine Learning | [Read](../19_AI_ML_PYTHON/19_AI_ML_Python.md) | [Revise](../19_AI_ML_PYTHON/19_Revision_AI_ML_Python.md) | ✅ Written |
| 20 | Professional Python Project Structure | [Read](../20_PROJECT_STRUCTURE/20_Project_Structure.md) | [Revise](../20_PROJECT_STRUCTURE/20_Revision_Project_Structure.md) | ✅ Written |
| 21 | Python Interview Revision | [Read](../21_INTERVIEW_REVISION/21_Interview_Revision.md) | [Run](../21_INTERVIEW_REVISION/21_Revision_Interview.py) | ✅ Written |
| 22 | Python Coding & DSA Practice | [Read](../22_PYTHON_CODING_PRACTICE/22_Python_Coding_Practice.md) | [Run](../22_PYTHON_CODING_PRACTICE/22_Revision_Python_Coding_Practice.py) | ✅ Written |

---

# 🧭 Learning Stages

```text
Stage 1 — Language basics        01 → 04
Stage 2 — Structured programs    05 → 08
Stage 3 — Advanced Python        09 → 14
Stage 4 — Engineering skills     15 → 17
Stage 5 — Specialization         18 (Data Engineering) / 19 (AI & ML)
Stage 6 — Projects & interviews  20 → 22
```

---

# 🔁 How to Study One Chapter

1. Read the full notes and type the examples yourself.
2. Change each example and predict the output before running it.
3. Answer the self-test questions without looking at the notes.
4. Return later and use only the revision file.
5. Reopen the full notes only for the concepts you could not recall.

Some examples are intentionally broken or use placeholder names to show a mistake or a pattern. The text around them says so.

---

# 🐍 Python Version

Use **Python 3.12 or newer**. The notes mention it when a feature needs a specific version.

Most chapters need only the standard library. These chapters also use external packages:

| Chapter | Packages |
|---|---|
| 15 | `requests`, `sqlalchemy`, `fastapi`, `httpx` |
| 16 | `pytest`, `requests` |
| 17 | `ruff`, `mypy`, `pre-commit` (command-line tools) |
| 18 | `pandas`, `pyarrow`, `pydantic`, `boto3` (AWS section only) |
| 19 | `numpy`, `pandas`, `matplotlib`, `scikit-learn`, `joblib`, `torch` (one example) |
| 20 | `pytest` |

The two revision programs run in a terminal:

```bash
python 21_INTERVIEW_REVISION/21_Revision_Interview.py
python 22_PYTHON_CODING_PRACTICE/22_Revision_Python_Coding_Practice.py
```

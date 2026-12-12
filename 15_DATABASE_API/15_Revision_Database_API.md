# 🐍 Python Engineering — 15. Revision: Database & API Programming

> **Purpose:** Quick but concept-rich revision of SQLite, transactions, HTTP, and API clients.
>
> Read this file after completing `15_Database_API.md`.
>
> **Rule:** Understand the concept first, then scan the code.

---

# 🧭 Complete Mental Map

```text
Database & API
│
├── SQLite
│   ├── CRUD
│   ├── Parameterized Queries
│   ├── Constraints
│   ├── Transactions
│   └── Joins & Indexes
│
├── HTTP
│   ├── Methods
│   ├── Status Codes
│   └── Headers & Authentication
│
├── API Client
│   ├── requests
│   ├── Errors
│   ├── Timeouts & Retries
│   └── Pagination
│
└── API Server
    └── FastAPI
```

---

# 🪶 01. SQLite Essentials

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as connection:
    connection.row_factory = sqlite3.Row
    connection.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT NOT NULL)")

    with connection:                      # transaction: commit or rollback
        connection.execute("INSERT INTO users (name) VALUES (?)", ("Alice",))

    row = connection.execute("SELECT * FROM users WHERE id = ?", (1,)).fetchone()
    print(row["name"])  # Alice
```

```text
closing(connection) → closes
with connection     → commits or rolls back, does NOT close
```

---

# 📝 02. CRUD

| Create | Read | Update | Delete |
|---|---|---|---|
| `INSERT` | `SELECT` | `UPDATE ... WHERE` | `DELETE ... WHERE` |
| `POST` | `GET` | `PUT` / `PATCH` | `DELETE` |

⚠️ No `WHERE` means **every** row.

---

# 🛡️ 03. Parameterized Queries

```text
❌ f"... WHERE name = '{name}'"
✅ "... WHERE name = ?", (name,)
```

Placeholders are for values only. Choose column names from an allow-list.

---

# 🔄 04. Transactions

All changes succeed together or none do.

```text
Atomicity    → all or nothing
Consistency  → rules stay valid
Isolation    → no interference
Durability   → survives a crash
```

---

# 🧱 05. Constraints, Joins, Indexes

```text
Constraints → NOT NULL, UNIQUE, CHECK, FOREIGN KEY
INNER JOIN  → only matching rows
LEFT JOIN   → all left rows, NULL when missing
Index       → fast search, slower writes
N+1         → one query per item; use a join
```

In SQLite, switch foreign keys on: `PRAGMA foreign_keys = ON`.

---

# 🔧 06. HTTP Methods

| Method | Meaning | Idempotent |
|---|---|---|
| `GET` | Read | Yes |
| `POST` | Create | No |
| `PUT` | Replace | Yes |
| `PATCH` | Change part | Not guaranteed |
| `DELETE` | Remove | Yes |

---

# 🚦 07. Status Codes

```text
200 OK                 201 Created           204 No Content
400 Bad Request        401 Not logged in     403 Not allowed
404 Not Found          409 Conflict          422 Invalid data
429 Too many requests
500 Server error       502 / 503 / 504 Temporary
```

---

# 🔑 08. Authentication

```text
Authentication → who are you?      (401)
Authorization  → what may you do?  (403)
Bearer token   → Authorization: Bearer <token>
```

Tokens belong in the environment or a secret manager, never in code, URLs, or logs.

---

# 📡 09. `requests` Template

```text
response = session.get(url, params=..., timeout=5)

if response.status_code == 404:
    return None

response.raise_for_status()
return response.json()
```

```text
json=    → JSON body
data=    → form body
params=  → query string
requests does NOT raise for 4xx / 5xx by itself
```

---

# ⏱️ 10. Timeouts and Retries

| Retry | Do not retry |
|---|---|
| Timeout, connection error | 400, 401, 403, 404, 422 |
| 429, 502, 503, 504 | `POST` without an idempotency key |

```text
delay = base * 2 ** attempt + random jitter
Limit the number of attempts, then raise.
```

---

# 📄 11. Pagination

```python
PAGES = {1: (["a", "b"], 2), 2: (["c"], None)}


def iter_items(get_page):
    page = 1
    while page is not None:
        items, page = get_page(page)
        yield from items


print(list(iter_items(PAGES.get)))  # ['a', 'b', 'c']
```

---

# 🏗️ 12. FastAPI in One Look

```python
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    price: float


@app.post("/items", status_code=201)
def create(item: Item) -> Item:
    return item


client = TestClient(app)
print(client.post("/items", json={"name": "pen", "price": 2}).status_code)  # 201
print(client.post("/items", json={"name": "pen"}).status_code)              # 422
```

---

# 🚫 13. Common Mistakes

```text
❌ SQL from f-strings
❌ Missing commit
❌ UPDATE / DELETE without WHERE
❌ No timeout
❌ Ignoring status codes
❌ Retrying 4xx errors
❌ Secrets in code
```

---

# 🎤 14. Interview Quick Fire

```text
Q: How do you stop SQL injection?
A: Parameterized queries.

Q: PUT or PATCH?
A: PUT replaces, PATCH changes part.

Q: 401 or 403?
A: Unknown user, or known user without permission.

Q: Why is idempotency important?
A: It makes retries safe.

Q: What does an index cost?
A: Storage and slower writes.
```

---

# 🧪 15. Final Self-Test

```text
1. Write a safe INSERT and a safe SELECT.

2. What does with connection do?

3. Explain a bank transfer as a transaction.

4. Explain ACID.

5. When do you use LEFT JOIN?

6. Explain the N+1 problem.

7. When does an index help?

8. List the HTTP methods and their idempotency.

9. Explain 200, 201, 204, 400, 401, 403, 404, 409, 422, 429, 500, 503.

10. What does raise_for_status() do?

11. Why is a timeout required?

12. Describe a correct retry strategy.

13. Which errors should never be retried?

14. How do you handle pagination cleanly?

15. Where do you store an API token?

16. What does FastAPI do with invalid input?
```

---

# ⚡ 16. One-Minute Revision

```text
?
→ Safe values

WITH CONNECTION
→ Commit or rollback

JOIN
→ Related data

INDEX
→ Fast search

GET
→ Read, safe to repeat

POST
→ Create, not safe to repeat

5XX
→ Maybe retry

TIMEOUT
→ Always set
```

---

# ✅ 17. Chapter Completion Checklist

```text
DATABASE & API
☐ SQLite
☐ CRUD
☐ Placeholders
☐ Transactions
☐ Constraints
☐ Joins and indexes
☐ HTTP methods
☐ Status codes
☐ Authentication
☐ requests
☐ Error handling
☐ Timeouts and retries
☐ Pagination
☐ FastAPI basics
```

---

# 🚀 Next Chapter

```text
13. Context Managers
        ↓
14. Concurrency & Asynchronous Python
        ↓
15. Database & API Programming
        ↓
15. Revision — Database & API Programming
        ↓
16. Testing & Debugging
```

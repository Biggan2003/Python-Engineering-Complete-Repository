# 🐍 Python Engineering — 15. Database & API Programming

> **Purpose:** Learn to store data reliably in a relational database and to exchange data with other systems over HTTP.
>
> This chapter moves from SQLite, CRUD operations, parameterized queries, and transactions to HTTP, REST, JSON APIs, the `requests` library, authentication, error handling, timeouts, and retries.
>
> **Important:** Databases and networks fail. Professional code is defined less by the successful request than by what happens when the request fails.

---

# 🗺️ Chapter Roadmap

```text
15. Database & API Programming
│
├── 01. Database Foundations
│   ├── Why a Database?
│   ├── SQLite
│   ├── Database Connections
│   └── Creating Tables
│
├── 02. CRUD Operations
│   ├── Create
│   ├── Read
│   ├── Update
│   ├── Delete
│   └── Parameterized Queries
│
├── 03. Reliable Data
│   ├── Constraints
│   ├── Transactions & Rollbacks
│   ├── Joins
│   ├── Indexes
│   ├── Repository Pattern
│   └── ORM Overview
│
├── 04. HTTP Foundations
│   ├── Request & Response
│   ├── REST APIs
│   ├── HTTP Methods
│   ├── Status Codes
│   └── Headers & Authentication
│
├── 05. Calling APIs
│   ├── Requests
│   ├── JSON APIs
│   ├── Sessions
│   ├── Error Handling
│   ├── Timeouts & Retries
│   └── Pagination
│
├── 06. Building an API
│   └── FastAPI Overview
│
└── 07. Practical Application
    └── API to Database Sync
```

---

# 🗄️ 01. Why Use a Database?

**A database stores structured data permanently and lets many users query and change it safely.**
A JSON or CSV file is fine for small, rarely changed data. It becomes a problem when several processes write at once, when you need only a few of a million rows, or when related changes must succeed together.

| Need | File | Database |
|---|---|---|
| Find some rows quickly | Read everything | Index |
| Several writers | Risk of corruption | Transactions and locks |
| All-or-nothing change | Hard | `COMMIT` / `ROLLBACK` |
| Data rules | Your code only | Constraints |
| Relations | Manual | Foreign keys and joins |

### Vocabulary

```text
Table        → a collection of records of one kind
Row          → one record
Column       → one field with a type
Primary key  → unique identifier of a row
Foreign key  → reference to a row in another table
Query        → a question or command written in SQL
```

---

# 🪶 02. SQLite

**SQLite is a complete relational database stored in a single file, and Python includes it as the `sqlite3` module.**
It needs no server and no installation, which makes it ideal for learning, desktop tools, tests, and small services.
Larger systems with many simultaneous writers normally use PostgreSQL or MySQL. The Python code looks very similar, because most drivers follow the same standard, **DB-API 2.0** (PEP 249).

```python
import sqlite3

# ":memory:" creates a temporary database in RAM.
connection = sqlite3.connect(":memory:")

row = connection.execute("SELECT 1 + 1").fetchone()
print(row)

connection.close()
```

Output:

```text
(2,)
```

---

# 🔌 03. Database Connections

**A connection represents an open session with the database and must be closed when it is no longer needed.**
With `sqlite3`, `with connection:` manages a **transaction** but does not close the connection. Use `contextlib.closing()` for closing.

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect("app.db")) as connection:
    with connection:
        connection.execute("CREATE TABLE IF NOT EXISTS notes (text TEXT)")
        connection.execute("INSERT INTO notes VALUES (?)", ("first",))

    print(connection.execute("SELECT count(*) FROM notes").fetchone())

try:
    connection.execute("SELECT 1")
except sqlite3.ProgrammingError as error:
    print(error)
```

Output:

```text
(1,)
Cannot operate on a closed database.
```

### Good defaults

```python
import sqlite3


def connect(path):
    connection = sqlite3.connect(path)

    # Access columns by name: row["name"] instead of row[1].
    connection.row_factory = sqlite3.Row

    # SQLite does not enforce foreign keys unless this is switched on.
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


connection = connect(":memory:")
row = connection.execute("SELECT 'Alice' AS name, 21 AS age").fetchone()
print(row["name"], row["age"], dict(row))
```

Output:

```text
Alice 21 {'name': 'Alice', 'age': 21}
```

---

# 🏗️ 04. Creating Tables

**`CREATE TABLE` defines the columns, their types, and the rules the data must follow.**

```python
import sqlite3

SCHEMA = """
CREATE TABLE users (
    id         INTEGER PRIMARY KEY,
    name       TEXT    NOT NULL,
    email      TEXT    NOT NULL UNIQUE,
    age        INTEGER CHECK (age >= 0),
    created_at TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP
);
"""

connection = sqlite3.connect(":memory:")
connection.executescript(SCHEMA)

columns = connection.execute("PRAGMA table_info(users)").fetchall()
print([column[1] for column in columns])
```

Output:

```text
['id', 'name', 'email', 'age', 'created_at']
```

| SQLite type | Python type |
|---|---|
| `INTEGER` | `int` |
| `REAL` | `float` |
| `TEXT` | `str` |
| `BLOB` | `bytes` |
| `NULL` | `None` |

Store dates as ISO 8601 text such as `2026-01-31T10:00:00+00:00`, and money as an integer number of the smallest unit. `INTEGER PRIMARY KEY` is filled automatically.

---

# 📝 05. CRUD Operations

**CRUD means Create, Read, Update, and Delete: the four basic operations on stored data.**

| Operation | SQL | HTTP equivalent |
|---|---|---|
| Create | `INSERT` | `POST` |
| Read | `SELECT` | `GET` |
| Update | `UPDATE` | `PUT` / `PATCH` |
| Delete | `DELETE` | `DELETE` |

```python
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT, age INTEGER)")

with connection:
    # Create one row and read the generated id.
    cursor = connection.execute(
        "INSERT INTO users (name, age) VALUES (?, ?)", ("Alice", 21)
    )
    print("new id:", cursor.lastrowid)

    # Create many rows with one prepared statement.
    connection.executemany(
        "INSERT INTO users (name, age) VALUES (?, ?)",
        [("Bob", 35), ("Charlie", 28)],
    )

    # Update.
    cursor = connection.execute("UPDATE users SET age = ? WHERE name = ?", (36, "Bob"))
    print("updated:", cursor.rowcount)

    # Delete.
    cursor = connection.execute("DELETE FROM users WHERE name = ?", ("Charlie",))
    print("deleted:", cursor.rowcount)

# Read.
print(connection.execute("SELECT id, name, age FROM users ORDER BY id").fetchall())
```

Output:

```text
new id: 1
updated: 1
deleted: 1
[(1, 'Alice', 21), (2, 'Bob', 36)]
```

### 🚨 The most expensive mistake

`UPDATE` or `DELETE` **without `WHERE`** changes every row in the table. Run the same `WHERE` in a `SELECT` first, and check `rowcount` before committing.

---

# 🔍 06. Reading Data

**A `SELECT` returns a cursor, which is an iterator over the resulting rows.**

```python
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE sales (city TEXT, amount INTEGER)")
connection.executemany(
    "INSERT INTO sales VALUES (?, ?)",
    [("Dhaka", 100), ("Khulna", 50), ("Dhaka", 300), ("Sylhet", 70)],
)

# One row, or None when nothing matches.
print(connection.execute("SELECT * FROM sales WHERE city = ?", ("Paris",)).fetchone())

# Iterate without loading everything into memory.
query = """
    SELECT city, SUM(amount) AS total, COUNT(*) AS orders
    FROM sales
    GROUP BY city
    HAVING total > 60
    ORDER BY total DESC
"""
for city, total, orders in connection.execute(query):
    print(city, total, orders)
```

Output:

```text
None
Dhaka 400 2
Sylhet 70 1
```

| Method | Use |
|---|---|
| Iterate over the cursor | Any size; lowest memory |
| `fetchone()` | One row or `None` |
| `fetchmany(n)` | Batches |
| `fetchall()` | Small results only |

### Best Practice

Let the database filter, sort, and aggregate. Do not load a million rows into Python to calculate one sum. Name the columns instead of using `SELECT *`.

---

# 🛡️ 07. Parameterized Queries

**A parameterized query sends the SQL text and the values separately, so a value can never be interpreted as SQL.**
Building SQL with f-strings creates an **SQL injection** vulnerability, one of the most serious and most common security errors.

```python
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE users (name TEXT, secret TEXT)")
connection.executemany("INSERT INTO users VALUES (?, ?)", [("alice", "A1"), ("bob", "B2")])

user_input = "nobody' OR '1'='1"

# ❌ DANGEROUS: the input becomes part of the SQL command.
unsafe = f"SELECT secret FROM users WHERE name = '{user_input}'"
print("unsafe:", connection.execute(unsafe).fetchall())

# ✅ SAFE: the input is only a value.
safe = "SELECT secret FROM users WHERE name = ?"
print("safe  :", connection.execute(safe, (user_input,)).fetchall())
```

Output:

```text
unsafe: [('A1',), ('B2',)]
safe  : []
```

### Named parameters

```python
import sqlite3

connection = sqlite3.connect(":memory:")
row = connection.execute("SELECT :a + :b", {"a": 2, "b": 3}).fetchone()
print(row[0])
```

Output:

```text
5
```

### Details to remember

```text
One value still needs a tuple: ("Alice",)  not  ("Alice")
Placeholders replace VALUES, not table or column names.
For dynamic column names, choose from a fixed allow-list.
PostgreSQL drivers use %s instead of ?.
```

---

# 🧱 08. Constraints

**Constraints are rules that the database enforces for every program that writes to it.**
Application checks give friendly messages; constraints guarantee correctness even when a check is forgotten.

```python
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("PRAGMA foreign_keys = ON")
connection.executescript("""
    CREATE TABLE users (id INTEGER PRIMARY KEY, email TEXT NOT NULL UNIQUE);
    CREATE TABLE orders (
        id      INTEGER PRIMARY KEY,
        user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
        amount  INTEGER NOT NULL CHECK (amount > 0)
    );
    INSERT INTO users VALUES (1, 'a@example.com');
""")

statements = [
    "INSERT INTO users (email) VALUES ('a@example.com')",
    "INSERT INTO orders (user_id, amount) VALUES (99, 10)",
    "INSERT INTO orders (user_id, amount) VALUES (1, -5)",
]

for statement in statements:
    try:
        connection.execute(statement)
    except sqlite3.IntegrityError as error:
        print(error)
```

Output:

```text
UNIQUE constraint failed: users.email
FOREIGN KEY constraint failed
CHECK constraint failed: amount > 0
```

---

# 🔄 09. Transactions & Rollbacks

**A transaction groups several changes so that either all of them are saved or none of them are.**
The classic example is a bank transfer: money must never leave one account without arriving in the other.
`with connection:` commits when the block succeeds and rolls back when it raises.

```python
import sqlite3

connection = sqlite3.connect(":memory:")
connection.executescript("""
    CREATE TABLE accounts (
        name    TEXT PRIMARY KEY,
        balance INTEGER NOT NULL CHECK (balance >= 0)
    );
    INSERT INTO accounts VALUES ('alice', 100), ('bob', 20);
""")


def transfer(connection, source, target, amount):
    # Both updates belong to one transaction.
    with connection:
        connection.execute(
            "UPDATE accounts SET balance = balance + ? WHERE name = ?", (amount, target)
        )
        connection.execute(
            "UPDATE accounts SET balance = balance - ? WHERE name = ?", (amount, source)
        )


def balances():
    return dict(connection.execute("SELECT name, balance FROM accounts"))


transfer(connection, "alice", "bob", 30)
print(balances())

try:
    transfer(connection, "alice", "bob", 500)
except sqlite3.IntegrityError:
    print("transfer rejected")

# Bob's first update was rolled back as well.
print(balances())
```

Output:

```text
{'alice': 70, 'bob': 50}
transfer rejected
{'alice': 70, 'bob': 50}
```

### ACID

| Letter | Meaning |
|---|---|
| Atomicity | All changes or none |
| Consistency | Rules are valid before and after |
| Isolation | Simultaneous transactions do not disturb each other |
| Durability | Committed data survives a crash |

### ⚠️ Forgetting to commit

Without `commit()` or `with connection:`, inserted rows disappear when the connection closes. This is the most common `sqlite3` beginner problem.

---

# 🔗 10. Joins

**A join combines rows from several tables through a related column.**

```python
import sqlite3

connection = sqlite3.connect(":memory:")
connection.executescript("""
    CREATE TABLE users  (id INTEGER PRIMARY KEY, name TEXT);
    CREATE TABLE orders (id INTEGER PRIMARY KEY, user_id INTEGER, amount INTEGER);
    INSERT INTO users  VALUES (1, 'Alice'), (2, 'Bob');
    INSERT INTO orders VALUES (1, 1, 50), (2, 1, 25);
""")

# INNER JOIN: only users that have orders.
print(connection.execute("""
    SELECT users.name, orders.amount
    FROM users JOIN orders ON orders.user_id = users.id
    ORDER BY orders.id
""").fetchall())

# LEFT JOIN: every user, even without orders.
print(connection.execute("""
    SELECT users.name, COALESCE(SUM(orders.amount), 0)
    FROM users LEFT JOIN orders ON orders.user_id = users.id
    GROUP BY users.id
""").fetchall())
```

Output:

```text
[('Alice', 50), ('Alice', 25)]
[('Alice', 75), ('Bob', 0)]
```

### ⚠️ The N+1 query problem

```text
1 query to load 100 users
+ 100 queries, one per user, to load the orders
= 101 queries

Solution: one JOIN, or one query with WHERE user_id IN (...)
```

---

# 🚀 11. Indexes

**An index is an additional data structure that lets the database find rows without reading the whole table.**
It works like the index of a book. The price is extra storage and slightly slower writes.

```python
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE events (id INTEGER PRIMARY KEY, user_id INTEGER, kind TEXT)")


def plan():
    rows = connection.execute("EXPLAIN QUERY PLAN SELECT * FROM events WHERE user_id = 5")
    return rows.fetchone()[3]


print(plan())
connection.execute("CREATE INDEX idx_events_user ON events (user_id)")
print(plan())
```

Output:

```text
SCAN events
SEARCH events USING INDEX idx_events_user (user_id=?)
```

### When to add one

```text
✅ Columns often used in WHERE, JOIN, or ORDER BY
✅ Foreign keys
❌ Very small tables
❌ Columns that are never searched
Measure with EXPLAIN before and after.
```

---

# 🏛️ 12. Repository Pattern

**A repository hides all SQL for one kind of object behind a small class.**
Business code then says *what* it needs, and only one place knows *how* it is stored.

```python
import sqlite3
from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    id: int
    name: str


class UserRepository:

    def __init__(self, connection):
        # The connection is injected, so tests can pass an in-memory database.
        self._connection = connection
        connection.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT)")

    def add(self, name):
        with self._connection:
            cursor = self._connection.execute("INSERT INTO users (name) VALUES (?)", (name,))
        return User(cursor.lastrowid, name)

    def get(self, user_id):
        row = self._connection.execute(
            "SELECT id, name FROM users WHERE id = ?", (user_id,)
        ).fetchone()
        return User(*row) if row else None


users = UserRepository(sqlite3.connect(":memory:"))
users.add("Alice")

print(users.get(1))
print(users.get(99))
```

Output:

```text
User(id=1, name='Alice')
None
```

---

# 🧬 13. ORM Overview

**An ORM (Object-Relational Mapper) maps classes to tables and objects to rows, so that most SQL is generated for you.**
SQLAlchemy is the most widely used Python ORM; Django includes its own.

```python
from sqlalchemy import String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column


class Base(DeclarativeBase):
    pass


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))


engine = create_engine("sqlite://")
Base.metadata.create_all(engine)

with Session(engine) as session:
    session.add_all([User(name="Alice"), User(name="Bob")])
    session.commit()

    names = session.scalars(select(User.name).where(User.name.startswith("A")))
    print(names.all())
```

Output:

```text
['Alice']
```

| Raw SQL | ORM |
|---|---|
| Full control, easy to tune | Less repetition |
| Good for reports and analytics | Good for CRUD-heavy applications |
| You map rows yourself | Tracks object changes |
| | Can hide slow queries (N+1) |

Learn SQL **first**. An ORM is a tool for people who understand what it generates.

---

# 🌐 14. HTTP Fundamentals

**HTTP is a request–response protocol: a client sends a request, and a server returns a response.**
It is *stateless*: the server does not automatically remember earlier requests, so each request must carry everything needed, such as an access token.

```text
Request                             Response
─────────────────────────           ─────────────────────────
POST /users HTTP/1.1                HTTP/1.1 201 Created
Host: api.example.com               Content-Type: application/json
Content-Type: application/json      Location: /users/7
Authorization: Bearer <token>

{"name": "Alice"}                   {"id": 7, "name": "Alice"}
```

### Parts of a URL

```python
from urllib.parse import parse_qs, urlencode, urlsplit

url = "https://api.example.com:443/users/7?active=true&page=2#top"
parts = urlsplit(url)

print(parts.scheme, parts.hostname, parts.port, parts.path)
print(parse_qs(parts.query))

# Always encode parameters instead of joining strings.
print(urlencode({"q": "data & ai", "page": 1}))
```

Output:

```text
https api.example.com 443 /users/7
{'active': ['true'], 'page': ['2']}
q=data+%26+ai&page=1
```

---

# 🧭 15. REST APIs

**REST is a style of API design in which URLs name resources (nouns) and HTTP methods name actions (verbs).**

| Good | Avoid |
|---|---|
| `GET /users` | `GET /getAllUsers` |
| `GET /users/7` | `GET /user?action=show&id=7` |
| `POST /users` | `POST /createUser` |
| `DELETE /users/7` | `GET /deleteUser/7` |
| `GET /users/7/orders` | `GET /ordersOfUser7` |

### Principles

```text
Resources have stable URLs
Methods have a standard meaning
Requests are stateless
Responses use standard status codes
Data is usually JSON
Versions are explicit: /v1/users
```

---

# 🔧 16. HTTP Methods

| Method | Purpose | Safe | Idempotent | Has a body |
|---|---|---|---|---|
| `GET` | Read | Yes | Yes | No |
| `POST` | Create or trigger | No | **No** | Yes |
| `PUT` | Replace completely | No | Yes | Yes |
| `PATCH` | Change some fields | No | Not guaranteed | Yes |
| `DELETE` | Remove | No | Yes | Usually no |

**Safe** means that it does not change data. **Idempotent** means that repeating the same request leaves the server in the same state as sending it once.

### Why idempotency matters

A request may reach the server while the response gets lost. Repeating a `PUT` is harmless; repeating a `POST /payments` could charge a customer twice. Serious APIs therefore accept an **idempotency key** header for `POST`.

### `PUT` vs `PATCH`

```text
Stored:  {"name": "Alice", "city": "Dhaka"}

PUT   {"name": "Alicia"}  → {"name": "Alicia"}                  (replaced)
PATCH {"name": "Alicia"}  → {"name": "Alicia", "city": "Dhaka"} (changed)
```

---

# 🚦 17. HTTP Status Codes

**The status code tells the client what happened, grouped by its first digit.**

| Code | Name | Meaning | What should the client do? |
|---|---|---|---|
| 200 | OK | Success | Use the body |
| 201 | Created | Resource created | Read `Location` or the body |
| 204 | No Content | Success without a body | Do not parse JSON |
| 301 / 308 | Moved Permanently | New URL | Follow and update the link |
| 304 | Not Modified | Cached copy is valid | Use the cache |
| 400 | Bad Request | Invalid request | Fix it; do not retry |
| 401 | Unauthorized | Not authenticated | Log in or refresh the token |
| 403 | Forbidden | Authenticated but not allowed | Do not retry |
| 404 | Not Found | Resource missing | Handle as "missing" |
| 409 | Conflict | State conflict, e.g. a duplicate | Resolve the conflict |
| 422 | Unprocessable Content | Validation failed | Fix the data |
| 429 | Too Many Requests | Rate limit | Wait (`Retry-After`), then retry |
| 500 | Internal Server Error | Server bug | Retry carefully |
| 502 / 503 / 504 | Gateway / Unavailable / Timeout | Temporary problem | Retry with backoff |

```text
2xx → success
3xx → go somewhere else
4xx → the client made a mistake
5xx → the server failed
```

```python
from http import HTTPStatus

print(HTTPStatus.NOT_FOUND.value, HTTPStatus.NOT_FOUND.phrase)
print(HTTPStatus(429).is_client_error)
```

Output:

```text
404 Not Found
True
```

---

# 🧪 18. A Local Practice Server

The following examples must work without an internet connection, so this small server is used as the "remote" API. You do not need to understand its code; save it as `practice_server.py`.

```python
# practice_server.py
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlsplit

users = {1: {"id": 1, "name": "Alice"}, 2: {"id": 2, "name": "Bob"}, 3: {"id": 3, "name": "Carl"}}
flaky_calls = {"count": 0}


class Handler(BaseHTTPRequestHandler):

    def reply(self, status, data=None, headers=None):
        body = b"" if data is None else json.dumps(data).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        for key, value in (headers or {}).items():
            self.send_header(key, value)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        url = urlsplit(self.path)
        if url.path == "/users":
            page = int(parse_qs(url.query).get("page", ["1"])[0])
            items = list(users.values())[(page - 1) * 2:page * 2]
            self.reply(200, {"items": items, "next_page": page + 1 if page * 2 < len(users) else None})
        elif url.path.startswith("/users/"):
            user = users.get(int(url.path.split("/")[-1]))
            self.reply(200, user) if user else self.reply(404, {"detail": "user not found"})
        elif url.path == "/private":
            ok = self.headers.get("Authorization") == "Bearer demo-token"
            self.reply(200, {"secret": 42}) if ok else self.reply(401, {"detail": "login required"})
        elif url.path == "/slow":
            time.sleep(1)
            self.reply(200, {})
        elif url.path == "/flaky":
            flaky_calls["count"] += 1
            self.reply(200, {"ok": True}) if flaky_calls["count"] % 3 == 0 else self.reply(503)

    def do_POST(self):
        data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if not data.get("name"):
            return self.reply(422, {"detail": "name is required"})
        new_id = max(users) + 1
        users[new_id] = {"id": new_id, "name": data["name"]}
        self.reply(201, users[new_id], {"Location": f"/users/{new_id}"})

    def do_DELETE(self):
        users.pop(int(self.path.split("/")[-1]), None)
        self.reply(204)

    def log_message(self, *args):
        pass


def start():
    """Start the server in the background and return its base URL."""
    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{server.server_port}"
```

With a real API, `BASE` would simply be a string such as `"https://api.example.com"`.

---

# 📡 19. The `requests` Library

**`requests` is the most widely used third-party library for sending HTTP requests from synchronous Python code.**
Install it with `python -m pip install requests`. For asynchronous code use `httpx` or `aiohttp`.

```python
import requests

from practice_server import start

BASE = start()

response = requests.get(f"{BASE}/users/1", timeout=5)

print(response.status_code)
print(response.ok)
print(response.headers["Content-Type"])
print(response.json())
```

Output:

```text
200
True
application/json
{'id': 1, 'name': 'Alice'}
```

| Attribute | Contains |
|---|---|
| `response.status_code` | The status code |
| `response.ok` | `True` below 400 |
| `response.json()` | Parsed JSON |
| `response.text` | Body as a string |
| `response.content` | Body as bytes (images, files) |
| `response.headers` | Headers, case-insensitive |
| `response.url` | Final URL after redirects |

### Query parameters

```python
import requests

from practice_server import start

BASE = start()

# params= encodes the values for you.
response = requests.get(f"{BASE}/users", params={"page": 2}, timeout=5)

print(response.url.endswith("/users?page=2"))
print(response.json())
```

Output:

```text
True
{'items': [{'id': 3, 'name': 'Carl'}], 'next_page': None}
```

---

# 📦 20. JSON APIs

**`json=` converts a dictionary to JSON and sets the correct `Content-Type` header; `data=` sends form data instead.**

```python
import requests

from practice_server import start

BASE = start()

created = requests.post(f"{BASE}/users", json={"name": "Dina"}, timeout=5)
print(created.status_code, created.json(), created.headers["Location"])

invalid = requests.post(f"{BASE}/users", json={"name": ""}, timeout=5)
print(invalid.status_code, invalid.json()["detail"])

deleted = requests.delete(f"{BASE}/users/1", timeout=5)
print(deleted.status_code, repr(deleted.text))

missing = requests.get(f"{BASE}/users/1", timeout=5)
print(missing.status_code)
```

Output:

```text
201 {'id': 4, 'name': 'Dina'} /users/4
422 name is required
204 ''
404
```

⚠️ Calling `.json()` on an empty or HTML body raises `requests.exceptions.JSONDecodeError`. Check the status first.

⚠️ External JSON can be different from what you expect. Use `.get()` for optional fields and validate important ones.

---

# 🔑 21. Headers & Authentication

**Headers carry information about a request, such as the format, the caller's identity, and caching rules.**

| Method | Header | Used for |
|---|---|---|
| API key | `X-API-Key: <key>` | Simple service access |
| Basic | `Authorization: Basic <base64>` | Simple internal tools (HTTPS only) |
| Bearer token | `Authorization: Bearer <token>` | OAuth 2.0, JWT |
| Cookie | `Cookie: session=...` | Browsers |

**Authentication** asks *who are you?* (failure: 401). **Authorization** asks *what may you do?* (failure: 403).

```python
import os

import requests

from practice_server import start

BASE = start()

# In a real project the token comes from the environment or a secret manager.
os.environ.setdefault("API_TOKEN", "demo-token")

print(requests.get(f"{BASE}/private", timeout=5).status_code)

headers = {"Authorization": f"Bearer {os.environ['API_TOKEN']}"}
print(requests.get(f"{BASE}/private", headers=headers, timeout=5).json())
```

Output:

```text
401
{'secret': 42}
```

### 🚨 Security Rules

```text
Never write tokens in source code or commit them to Git.
Never put tokens in URLs; URLs end up in logs.
Never log the Authorization header.
Always use HTTPS, and never disable certificate checks (verify=False).
```

---

# 🤝 22. Sessions

**A `Session` reuses the underlying connection and shares settings such as headers between requests.**
It is faster when you call the same host several times, because the connection does not have to be created again.

```python
import requests

from practice_server import start

BASE = start()

with requests.Session() as session:
    session.headers.update({"Authorization": "Bearer demo-token"})

    print(session.get(f"{BASE}/private", timeout=5).status_code)
    print(session.get(f"{BASE}/users/2", timeout=5).json()["name"])
```

Output:

```text
200
Bob
```

`requests` has no default timeout, and a session does not accept one either, so pass `timeout=` every time.

---

# 🧯 23. API Error Handling

**`requests` raises an exception for network problems, but not for 4xx or 5xx responses unless you call `raise_for_status()`.**

```python
import requests

from practice_server import start

BASE = start()


def get_user(user_id):
    try:
        response = requests.get(f"{BASE}/users/{user_id}", timeout=5)

        # A missing user is an expected result, not a failure.
        if response.status_code == 404:
            return None

        # Any other 4xx / 5xx becomes an exception.
        response.raise_for_status()
        return response.json()

    except requests.Timeout as error:
        raise RuntimeError("user service is too slow") from error
    except requests.ConnectionError as error:
        raise RuntimeError("user service is unreachable") from error


print(get_user(2))
print(get_user(99))
```

Output:

```text
{'id': 2, 'name': 'Bob'}
None
```

### Exception hierarchy

```text
requests.RequestException
├── ConnectionError
│   └── ConnectTimeout (also a Timeout)
├── Timeout
│   ├── ConnectTimeout
│   └── ReadTimeout
├── HTTPError          (from raise_for_status)
└── JSONDecodeError    (from .json())
```

---

# ⏱️ 24. Timeouts & Retries

**Without a timeout, a request can wait forever and block your whole program.**
`timeout=(connect, read)` sets two limits: the time to establish the connection, and the longest wait between received bytes.

```python
import requests

from practice_server import start

BASE = start()

try:
    requests.get(f"{BASE}/slow", timeout=(3, 0.2))
except requests.ReadTimeout:
    print("gave up after 0.2 seconds")
```

Output:

```text
gave up after 0.2 seconds
```

### Retry with exponential backoff

**Backoff** means waiting longer after each failure. **Jitter** means adding a little randomness, so that many clients do not retry at the same moment.

```python
import random
import time

import requests

from practice_server import start

BASE = start()
TEMPORARY = {429, 502, 503, 504}


def get_with_retry(url, attempts=4, base_delay=0.01):
    for attempt in range(1, attempts + 1):
        try:
            response = requests.get(url, timeout=5)

            if response.status_code not in TEMPORARY:
                response.raise_for_status()      # 400, 404 …: do not retry
                return response

            problem = f"status {response.status_code}"
        except (requests.ConnectionError, requests.Timeout) as error:
            problem = type(error).__name__

        if attempt == attempts:
            raise RuntimeError(f"failed after {attempts} attempts: {problem}")

        delay = base_delay * 2 ** (attempt - 1)
        print(f"attempt {attempt}: {problem}")
        time.sleep(delay + random.uniform(0, delay))


print(get_with_retry(f"{BASE}/flaky").json())
```

Output:

```text
attempt 1: status 503
attempt 2: status 503
{'ok': True}
```

### When to retry

```text
✅ Timeouts, connection errors, 429, 502, 503, 504
✅ GET, PUT, DELETE (idempotent)
❌ 400, 401, 403, 404, 422 — repeating will not help
❌ POST without an idempotency key
```

For production, `requests` can use `urllib3.util.Retry` through an `HTTPAdapter`, and the `tenacity` library offers a general retry decorator.

---

# 📄 25. Pagination

**APIs return large collections in pages, and a generator hides this detail from the caller.**

```python
import requests

from practice_server import start

BASE = start()


def iter_users(session):
    page = 1

    while page is not None:
        response = session.get(f"{BASE}/users", params={"page": page}, timeout=5)
        response.raise_for_status()
        data = response.json()

        yield from data["items"]
        page = data["next_page"]


with requests.Session() as session:
    print([user["name"] for user in iter_users(session)])
```

Output:

```text
['Alice', 'Bob', 'Carl']
```

| Style | Example | Note |
|---|---|---|
| Page number | `?page=3` | Simple; may skip or repeat items when data changes |
| Offset / limit | `?offset=40&limit=20` | Slow for very large offsets |
| Cursor | `?cursor=abc123` | Stable and fast; best for large data |

---

# 🏗️ 26. Building an API — FastAPI Overview

**FastAPI is a web framework that uses type hints to validate requests and to generate documentation.**
Run a real server with `uvicorn main:app --reload` and open `/docs`. The test client below calls the app without a network.

```python
from fastapi import FastAPI, HTTPException, status
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

app = FastAPI()
users: dict[int, dict] = {}


class UserIn(BaseModel):
    name: str = Field(min_length=1)
    age: int = Field(ge=0)


class UserOut(UserIn):
    id: int


@app.post("/users", status_code=status.HTTP_201_CREATED)
def create_user(user: UserIn) -> UserOut:
    new_id = len(users) + 1
    users[new_id] = {"id": new_id, **user.model_dump()}
    return UserOut(**users[new_id])


@app.get("/users/{user_id}")
def read_user(user_id: int) -> UserOut:
    if user_id not in users:
        raise HTTPException(status_code=404, detail="user not found")
    return UserOut(**users[user_id])


client = TestClient(app)

print(client.post("/users", json={"name": "Alice", "age": 21}).json())
print(client.get("/users/1").status_code)
print(client.get("/users/9").json())
print(client.post("/users", json={"name": "", "age": -1}).status_code)
```

Output:

```text
{'name': 'Alice', 'age': 21, 'id': 1}
200
{'detail': 'user not found'}
422
```

The function received validated data; invalid input never reached it.

---

# 🧪 27. Complete Practical Example

This program downloads all users from a paginated API and stores them in SQLite. It can run many times without creating duplicates.

```python
import logging
import sqlite3
from contextlib import closing

import requests

from practice_server import start

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
logger = logging.getLogger("sync")


# API layer: knows HTTP, knows nothing about the database.
class UserApi:

    def __init__(self, base_url, session, timeout=5):
        self._base_url = base_url
        self._session = session
        self._timeout = timeout

    def iter_users(self):
        page = 1
        while page is not None:
            response = self._session.get(
                f"{self._base_url}/users",
                params={"page": page},
                timeout=self._timeout,
            )
            response.raise_for_status()
            data = response.json()
            yield from data["items"]
            page = data["next_page"]


# Storage layer: knows SQL, knows nothing about HTTP.
class UserStore:

    def __init__(self, connection):
        self._connection = connection
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id   INTEGER PRIMARY KEY,
                name TEXT NOT NULL
            )
        """)

    def save_all(self, users):
        # UPSERT: insert new rows and update existing ones.
        with self._connection:
            self._connection.executemany(
                """
                INSERT INTO users (id, name) VALUES (:id, :name)
                ON CONFLICT (id) DO UPDATE SET name = excluded.name
                """,
                users,
            )

    def count(self):
        return self._connection.execute("SELECT COUNT(*) FROM users").fetchone()[0]


# Application layer: connects both.
def sync(api, store):
    # Download everything first, so that a network error in the middle
    # never leaves an open database transaction.
    users = list(api.iter_users())
    store.save_all(users)
    logger.info("received %s users", len(users))


def main():
    base_url = start()

    with closing(sqlite3.connect("sync.db")) as connection, requests.Session() as session:
        api = UserApi(base_url, session)
        store = UserStore(connection)

        try:
            sync(api, store)
            sync(api, store)          # safe to repeat
        except requests.RequestException:
            logger.exception("synchronisation failed")
            raise SystemExit(1)

        print("stored:", store.count())


if __name__ == "__main__":
    main()
```

Output:

```text
stored: 3
```

The log messages are not part of this output, because `logging` writes to standard error.

### Concepts Used

```text
Layers with one responsibility each
Dependency injection
Pagination generator
Parameterized UPSERT
Transaction
Timeout and raise_for_status()
Idempotent design
```

---

# ⚠️ 28. Common Mistakes

```text
❌ Building SQL with f-strings
❌ Forgetting commit()
❌ UPDATE or DELETE without WHERE
❌ Loading a whole table to count rows in Python
❌ One query per loop iteration (N+1)
❌ Requests without a timeout
❌ Ignoring the status code
❌ Retrying every error, including 400 and 404
❌ Retrying POST blindly
❌ Parsing JSON from an error page
❌ Secrets in source code
❌ Sharing one sqlite3 connection between threads
```

---

# 🌍 29. Real-Life Project Applications

```text
Backend
→ REST service with a relational database

Data engineering
→ Scheduled API ingestion into a warehouse

AI / ML
→ Store experiments, call model APIs

Automation
→ Connect two systems that do not know each other

Desktop tools
→ SQLite as a local application file

Monitoring
→ Poll service health endpoints
```

---

# 🎤 30. Interview Perspective

### What is SQL injection, and how do you prevent it?

An attack in which input is executed as SQL. Prevent it with parameterized queries; never build SQL from strings.

### What is a transaction?

A group of operations that is committed completely or rolled back completely.

### What does ACID mean?

Atomicity, consistency, isolation, durability.

### `PUT` vs `PATCH` vs `POST`?

`POST` creates or triggers, `PUT` replaces, `PATCH` changes part. `PUT` is idempotent; `POST` is not.

### 401 vs 403?

401: the server does not know who you are. 403: it knows you, but you are not allowed.

### Which errors would you retry?

Temporary ones: timeouts, connection errors, 429, 502–504, with exponential backoff and a maximum number of attempts, and only for operations that are safe to repeat.

### What is the N+1 problem?

One query for a list plus one query for each item. Replace it with a join or a single batched query.

### Why use an index? What does it cost?

Faster reads on the indexed columns, at the price of storage and slower writes.

---

# 🧪 31. Final Self-Test — 35 Questions

> **Rule:** Close the notes and answer from memory.

```text
1. When is a database better than a JSON file?

2. What is SQLite good for, and when is it not enough?

3. What is the difference between a primary key and a foreign key?

4. Does "with connection" close a sqlite3 connection?

5. What does CRUD stand for?

6. How do you insert many rows efficiently?

7. What do fetchone(), fetchall(), and iteration return?

8. What is SQL injection? Show an example.

9. Why does a placeholder prevent it?

10. Can a placeholder replace a table name?

11. What is a constraint? Name four kinds.

12. What is a transaction?

13. What happens to a transaction when an exception occurs?

14. Explain ACID.

15. What is the difference between INNER JOIN and LEFT JOIN?

16. What is the N+1 problem?

17. What does an index do, and what does it cost?

18. What does a repository class hide?

19. What are the advantages and risks of an ORM?

20. What does "HTTP is stateless" mean?

21. What makes a URL RESTful?

22. What does idempotent mean? Which methods are idempotent?

23. What is the difference between PUT and PATCH?

24. What do the five classes of status codes mean?

25. What is the difference between 401 and 403?

26. When does a server return 429?

27. What is the difference between json= and data= in requests?

28. Does requests raise an exception for a 404?

29. What does raise_for_status() do?

30. Why must every request have a timeout?

31. What are exponential backoff and jitter?

32. Which requests are safe to retry?

33. Why is a Session faster?

34. How do you hide pagination from the caller?

35. Where should API tokens be stored?
```

---

# 🏋️ 32. Practice Problems

```text
1. Create tables authors and books (one author, many books) and list
   every author with the number of books, including zero.
2. Write safe_sort(connection, column) that sorts by a column chosen
   by the user without allowing SQL injection.
3. Write classify(status) that returns "ok", "retry", "auth",
   "client error", or "server error".
4. Write a cached GET that returns the stored result for 60 seconds.
```

### Solutions

```python
import sqlite3
import time

# 1. LEFT JOIN keeps authors without books.
connection = sqlite3.connect(":memory:")
connection.executescript("""
    CREATE TABLE authors (id INTEGER PRIMARY KEY, name TEXT);
    CREATE TABLE books (title TEXT, author_id INTEGER REFERENCES authors(id));
    INSERT INTO authors VALUES (1, 'Rahim'), (2, 'Karim');
    INSERT INTO books VALUES ('SQL', 1), ('Python', 1);
""")
print(connection.execute("""
    SELECT authors.name, COUNT(books.title)
    FROM authors LEFT JOIN books ON books.author_id = authors.id
    GROUP BY authors.id ORDER BY authors.id
""").fetchall())


# 2. Column names come from an allow-list.
def safe_sort(connection, column):
    allowed = {"id", "name"}
    if column not in allowed:
        raise ValueError(f"cannot sort by {column!r}")
    return connection.execute(f"SELECT name FROM authors ORDER BY {column}").fetchall()


print(safe_sort(connection, "name"))


# 3. The order of the checks matters.
def classify(status):
    if status < 400:
        return "ok"
    if status in {429, 502, 503, 504}:
        return "retry"
    if status in {401, 403}:
        return "auth"
    return "client error" if status < 500 else "server error"


print([classify(code) for code in (200, 503, 401, 404, 500)])


# 4. The fetch function and the clock are injected for easy testing.
class CachedGet:
    def __init__(self, fetch, ttl=60, clock=time.monotonic):
        self.fetch, self.ttl, self.clock = fetch, ttl, clock
        self.cache = {}

    def __call__(self, url):
        saved = self.cache.get(url)
        if saved and self.clock() - saved[0] < self.ttl:
            return saved[1]
        value = self.fetch(url)
        self.cache[url] = (self.clock(), value)
        return value


calls = []
get = CachedGet(lambda url: calls.append(url) or len(calls))
print(get("/a"), get("/a"), get("/b"))
```

Output:

```text
[('Rahim', 2), ('Karim', 0)]
[('Karim',), ('Rahim',)]
['ok', 'retry', 'auth', 'client error', 'server error']
1 1 2
```

---

# ⚡ 33. Quick Revision

```text
CRUD
→ INSERT, SELECT, UPDATE, DELETE

PLACEHOLDER
→ Value, never SQL

TRANSACTION
→ All or nothing

ROLLBACK
→ Undo everything since the start

CONSTRAINT
→ Rule enforced by the database

JOIN
→ Combine related tables

INDEX
→ Faster reads, slower writes

REST
→ Resources + standard methods

IDEMPOTENT
→ Repeating changes nothing more

2XX / 4XX / 5XX
→ Success / client error / server error

TIMEOUT
→ Always

BACKOFF
→ Wait longer after each failure

SESSION
→ Reuse the connection

PAGINATION
→ Hide it in a generator
```

---

# 🧠 34. Final Mental Model

```text
        Client code
             │
   ┌─────────┴──────────┐
   ↓                    ↓
HTTP API             Database
   │                    │
method + URL         SQL + parameters
headers + JSON       transaction
   │                    │
   ↓                    ↓
status code          rows / IntegrityError
   │                    │
2xx → use it         success → COMMIT
4xx → fix request    failure → ROLLBACK
5xx → retry
timeout → retry
```

---

# ✅ 35. Chapter Completion Checklist

```text
DATABASE
☐ SQLite connection
☐ Creating tables
☐ CRUD
☐ Reading rows
☐ Parameterized queries
☐ Constraints
☐ Transactions
☐ Joins
☐ Indexes
☐ Repository
☐ ORM overview

HTTP
☐ Request and response
☐ REST
☐ Methods
☐ Idempotency
☐ Status codes
☐ Headers
☐ Authentication vs authorization

CLIENT
☐ requests
☐ JSON
☐ Session
☐ raise_for_status()
☐ Timeout
☐ Retry with backoff
☐ Pagination

SERVER
☐ FastAPI route
☐ Request validation

SECURITY
☐ No SQL from strings
☐ No secrets in code
☐ HTTPS

REVISION
☐ I solved the practice problems.
☐ I can answer the 35 self-test questions.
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
16. Testing & Debugging
```

> **Detailed learning:** `15_Database_API.md`
>
> **Next revision:** `15_Revision_Database_API.md`
>
> **Next chapter:** `16_Testing_Debugging.md`

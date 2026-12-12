# 🐍 Python Engineering — 18. Python for Data Engineering

> **Purpose:** Learn to move data reliably from many sources into a trustworthy, usable form.
>
> This chapter moves from data ingestion, cleaning, and validation to ETL and ELT, batch processing, pandas, database pipelines, error handling, data quality, AWS automation, and a complete end-to-end pipeline.
>
> **Important:** Anyone can write a script that works on good data once. A data engineer builds a pipeline that handles bad data, can be restarted safely, and reports what it did.

---

# 🗺️ Chapter Roadmap

```text
18. Python for Data Engineering
│
├── 01. Foundations
│   ├── What is Data Engineering?
│   ├── ETL & ELT Concepts
│   └── Pipeline Properties
│
├── 02. Data Ingestion
│   ├── CSV Sources
│   ├── JSON Sources
│   ├── API Sources
│   └── Incremental Loading
│
├── 03. Data Cleaning & Transformation
│   ├── Types
│   ├── Missing Values
│   ├── Duplicates
│   └── Normalization
│
├── 04. Pandas for Data Engineering
│   ├── Reading
│   ├── Cleaning
│   ├── Aggregating
│   ├── Merging
│   ├── Chunks
│   └── Parquet
│
├── 05. Data Validation
│   ├── Row Validation
│   ├── Data Quality Checks
│   └── Quarantine
│
├── 06. Pipelines
│   ├── Batch Processing
│   ├── Database Data Pipelines
│   ├── Idempotency
│   ├── Error Handling
│   ├── Logging
│   └── Orchestration
│
├── 07. Cloud
│   └── Boto3 & AWS Automation
│
└── 08. Practical Application
    └── End-to-End Python Data Pipeline
```

---

# 🧠 01. What Is Data Engineering?

**Data engineering is the work of collecting, transforming, storing, and delivering data so that other people and systems can use it with confidence.**
Analysts, data scientists, and applications all depend on it: a model trained on broken data is broken too.

```text
Sources            Pipeline                Storage             Consumers
────────           ─────────               ─────────           ──────────
Application DB ─┐
CSV files      ─┼→ ingest → clean →  ─→ data lake     ─→ dashboards
APIs           ─┤  validate → load      warehouse        ML models
Events         ─┘                                        applications
```

| Role | Main question |
|---|---|
| Data engineer | Is the data complete, correct, and on time? |
| Data analyst | What does the data tell us? |
| Data scientist | What can we predict from it? |

### Why Python?

It connects everything: files, databases, APIs, and cloud services. For heavy processing, Python usually *controls* faster engines, such as a SQL database, pandas, Polars, or Spark.

---

# 🔄 02. ETL & ELT Concepts

**ETL extracts data, transforms it, and then loads the result. ELT loads the raw data first and transforms it inside the target system.**

```text
ETL:  Source → Extract → Transform → Load → Warehouse

ELT:  Source → Extract → Load (raw) → Transform with SQL → Tables
```

| | ETL | ELT |
|---|---|---|
| Transformation happens in | Python or a processing engine | The warehouse (SQL) |
| Raw data is kept | Not always | Yes |
| Good when | Data must be cleaned or masked before storage | The warehouse is powerful and needs change often |
| Typical tools | Python, pandas, Spark | SQL, dbt, BigQuery, Snowflake |

### Layers

Many teams store data in three layers:

```text
Bronze / raw      → exactly as received; never changed
Silver / cleaned  → typed, validated, deduplicated
Gold / curated    → aggregated tables for a business question
```

Keeping the raw data is valuable: if a transformation had a bug, you can repeat it.

---

# 🏅 03. Properties of a Good Pipeline

```text
Idempotent
→ Running it twice gives the same result as running it once

Restartable
→ After a failure it can continue or start again safely

Observable
→ It reports counts, durations, and errors

Validated
→ Bad data is detected and isolated, not silently loaded

Incremental
→ It processes only new or changed data

Documented
→ Columns, owners, and schedule are known
```

**Idempotency is the most important one**, because every pipeline will fail one day and must then be run again.

---

# 📥 04. Data Ingestion — CSV

**Ingestion means bringing data from a source into your system, as unchanged as possible.**
CSV is the most common exchange format and the least reliable: it has no types, and delimiters, encodings, and quoting differ.

```python
import csv
from pathlib import Path

Path("sales.csv").write_text(
    "id,city,amount\n"
    "1,Dhaka,100\n"
    '2,"Cox\'s Bazar, BD",250\n'
    "3,Sylhet,\n",
    encoding="utf-8",
)


def read_csv(path):
    # utf-8-sig also removes the invisible BOM that Excel adds.
    with open(path, newline="", encoding="utf-8-sig") as file:
        yield from csv.DictReader(file)


for row in read_csv("sales.csv"):
    print(row)
```

Output:

```text
{'id': '1', 'city': 'Dhaka', 'amount': '100'}
{'id': '2', 'city': "Cox's Bazar, BD", 'amount': '250'}
{'id': '3', 'city': 'Sylhet', 'amount': ''}
```

### Typical CSV problems

```text
Every value is text, also numbers and dates
Missing values appear as "", "NA", "null", or "-"
Wrong encoding shows strange characters (Ã©)
A different delimiter (; or tab)
Leading zeros are lost when IDs are converted to numbers
Extra or missing columns
```

---

# 🧾 05. Data Ingestion — JSON and JSON Lines

**JSON stores nested data; JSON Lines (JSONL) stores one JSON object per line and can therefore be streamed.**
For large data JSONL is much better than one huge JSON array, which must be loaded completely.

```python
import json
from pathlib import Path

Path("events.jsonl").write_text(
    '{"id": 1, "user": {"name": "Alice"}, "tags": ["a", "b"]}\n'
    '{"id": 2, "user": {"name": "Bob"}}\n'
    '{"id": 3, "user": \n',
    encoding="utf-8",
)


def read_jsonl(path):
    with open(path, encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            try:
                yield json.loads(line)
            except json.JSONDecodeError as error:
                # One broken line must not stop the whole file.
                print(f"line {number} skipped: {error.msg}")


# Flatten the nested structure into table columns.
def flatten(event):
    return {
        "id": event["id"],
        "user_name": event["user"]["name"],
        "tag_count": len(event.get("tags", [])),
    }


for event in read_jsonl("events.jsonl"):
    print(flatten(event))
```

Output:

```text
{'id': 1, 'user_name': 'Alice', 'tag_count': 2}
{'id': 2, 'user_name': 'Bob', 'tag_count': 0}
line 3 skipped: Expecting value
```

---

# 🌐 06. Data Ingestion — APIs

**An API source needs pagination, timeouts, retries, and respect for rate limits.**
Chapter 15 explained these techniques. In a pipeline, also save the raw response before transforming it.

```python
import json
from datetime import datetime, timezone
from pathlib import Path

# Stand-in for session.get(url, params={"page": page}, timeout=10).json()
FAKE_API = {
    1: {"items": [{"id": 1}, {"id": 2}], "next_page": 2},
    2: {"items": [{"id": 3}], "next_page": None},
}


def fetch_pages(get_page):
    page = 1
    while page is not None:
        response = get_page(page)
        yield page, response
        page = response["next_page"]


def save_raw(folder, get_page, run_time):
    # A folder per run date keeps the history and makes reruns simple.
    target = Path(folder) / f"date={run_time:%Y-%m-%d}"
    target.mkdir(parents=True, exist_ok=True)

    for page, response in fetch_pages(get_page):
        path = target / f"page-{page:04d}.json"
        path.write_text(json.dumps(response["items"]), encoding="utf-8")
        yield path


run_time = datetime(2026, 1, 31, tzinfo=timezone.utc)

for path in save_raw("raw", FAKE_API.get, run_time):
    print(path.as_posix(), path.read_text(encoding="utf-8"))
```

Output:

```text
raw/date=2026-01-31/page-0001.json [{"id": 1}, {"id": 2}]
raw/date=2026-01-31/page-0002.json [{"id": 3}]
```

---

# ➕ 07. Incremental Loading

**Incremental loading processes only the data that is new or changed since the last successful run.**
The position is stored as a **watermark**, for example the latest `updated_at` value.

```python
source = [
    {"id": 1, "updated_at": "2026-01-01T10:00:00Z"},
    {"id": 2, "updated_at": "2026-01-02T10:00:00Z"},
    {"id": 3, "updated_at": "2026-01-03T10:00:00Z"},
]


def load_new(rows, watermark):
    # ISO 8601 text in one time zone sorts correctly as text.
    new = [row for row in rows if row["updated_at"] > watermark]
    latest = max((row["updated_at"] for row in new), default=watermark)
    return new, latest


new, watermark = load_new(source, "2026-01-01T10:00:00Z")
print([row["id"] for row in new], watermark)

new, watermark = load_new(source, watermark)
print(new, watermark)
```

Output:

```text
[2, 3] 2026-01-03T10:00:00Z
[] 2026-01-03T10:00:00Z
```

### Rules

```text
Save the new watermark only AFTER the data was stored successfully
Rows may arrive late: read a small overlap again and remove duplicates
Deleted rows are invisible to this method; use a full load or
change data capture (CDC) when deletions matter
```

---

# 🧹 08. Data Cleaning & Transformation

**Cleaning turns raw text into consistent, typed values; transformation changes the structure to fit its purpose.**
Write one small pure function per rule, so that each rule has a name and a test.

```python
from datetime import date, datetime
from decimal import Decimal, InvalidOperation

MISSING = {"", "na", "n/a", "null", "none", "-"}


def clean_text(value):
    # Remove outer spaces and collapse repeated ones.
    text = " ".join((value or "").split())
    return None if text.lower() in MISSING else text


def parse_amount(value):
    text = clean_text(value)
    if text is None:
        return None
    try:
        return Decimal(text.replace(",", ""))
    except InvalidOperation:
        raise ValueError(f"invalid amount: {value!r}") from None


def parse_date(value):
    for pattern in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(value.strip(), pattern).date()
        except ValueError:
            continue
    raise ValueError(f"invalid date: {value!r}")


print(clean_text("  cox's   bazar "), clean_text(" N/A "))
print(parse_amount("1,250.50"), parse_amount(""))
print(parse_date("31/01/2026") == date(2026, 1, 31))
```

Output:

```text
cox's bazar None
1250.50 None
True
```

### ⚠️ Ambiguous dates

`03/04/2026` is 3 April or 4 March, depending on the country. No program can guess this reliably. Find out the format of the source and write it down.

### Deduplication

```python
rows = [
    {"id": 1, "city": "Dhaka", "version": 1},
    {"id": 1, "city": "Dhaka North", "version": 2},
    {"id": 2, "city": "Sylhet", "version": 1},
]

# Keep the newest version of every id.
latest = {}
for row in sorted(rows, key=lambda row: row["version"]):
    latest[row["id"]] = row

print(list(latest.values()))
```

Output:

```text
[{'id': 1, 'city': 'Dhaka North', 'version': 2}, {'id': 2, 'city': 'Sylhet', 'version': 1}]
```

---

# 🛡️ 09. Data Validation

**Validation checks every record against explicit rules before it enters the system.**
Rejected records are not thrown away: they go to a **quarantine** together with the reason, so that someone can repair them.

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Sale:
    id: int
    city: str
    amount: int


def validate(row):
    """Return all problems of one row, not only the first."""
    errors = []

    if not str(row.get("id", "")).isdigit():
        errors.append("id must be a number")
    if not row.get("city"):
        errors.append("city is missing")
    try:
        if int(row.get("amount", "")) < 0:
            errors.append("amount is negative")
    except ValueError:
        errors.append("amount is not a number")

    return errors


def split(rows):
    valid, quarantine = [], []

    for row in rows:
        if errors := validate(row):
            quarantine.append({"row": row, "errors": errors})
        else:
            valid.append(Sale(int(row["id"]), row["city"], int(row["amount"])))

    return valid, quarantine


valid, quarantine = split([
    {"id": "1", "city": "Dhaka", "amount": "100"},
    {"id": "x", "city": "", "amount": "abc"},
    {"id": "3", "city": "Sylhet", "amount": "-5"},
])

print(valid)
for item in quarantine:
    print(item["errors"])
```

Output:

```text
[Sale(id=1, city='Dhaka', amount=100)]
['id must be a number', 'city is missing', 'amount is not a number']
['amount is negative']
```

### The same idea with Pydantic

```python
from datetime import date

from pydantic import BaseModel, Field, ValidationError


class Sale(BaseModel):
    id: int
    city: str = Field(min_length=1)
    amount: int = Field(ge=0)
    day: date


print(Sale.model_validate({"id": "1", "city": "Dhaka", "amount": "100", "day": "2026-01-31"}))

try:
    Sale.model_validate({"id": "x", "city": "", "amount": -5, "day": "yesterday"})
except ValidationError as error:
    print([problem["loc"][0] for problem in error.errors()])
```

Output:

```text
id=1 city='Dhaka' amount=100 day=datetime.date(2026, 1, 31)
['id', 'city', 'amount', 'day']
```

---

# 🐼 10. Pandas for Data Engineering

**pandas provides the `DataFrame`, a table in memory with typed columns and fast operations on whole columns.**
It is excellent for data that fits into memory: roughly up to a few gigabytes. Chapter 19 covers DataFrames from the analysis side; here the focus is on reliable pipelines.

### Read with explicit types

```python
import io

import pandas as pd

csv_text = """id,phone,amount,day
1,0171,100,2026-01-01
2,0182,,2026-01-02
3,0193,300,2026-01-02
"""

data = pd.read_csv(
    io.StringIO(csv_text),
    # Without dtype, "0171" would become the number 171.
    dtype={"id": "int64", "phone": "string", "amount": "Int64"},
    parse_dates=["day"],
)

print(data)
print(data["phone"].iloc[0], data["amount"].isna().sum())
```

Output:

```text
   id phone  amount        day
0   1  0171     100 2026-01-01
1   2  0182    <NA> 2026-01-02
2   3  0193     300 2026-01-02
0171 1
```

`"Int64"` with a capital *I* is an integer column that allows missing values. An ordinary integer column with a missing value would become `float64`.

### Clean in a readable chain

```python
import pandas as pd

raw = pd.DataFrame({
    "id": [1, 1, 2, 3],
    "city": [" dhaka", "DHAKA ", "sylhet", None],
    "amount": ["100", "150", "bad", "70"],
})

cleaned = (
    raw
    .assign(
        city=lambda df: df["city"].str.strip().str.title(),
        # Invalid numbers become NaN, so that they can be counted.
        amount=lambda df: pd.to_numeric(df["amount"], errors="coerce"),
    )
    .dropna(subset=["city", "amount"])
    .drop_duplicates(subset="id", keep="last")
    .reset_index(drop=True)
)

print(cleaned)
print("removed:", len(raw) - len(cleaned))
```

Output:

```text
   id   city  amount
0   1  Dhaka   150.0
removed: 3
```

The duplicate of id 1, the row with the invalid amount, and the row without a city were removed. Always report such a number; a silent `dropna()` hides data loss.

---

# 🧮 11. Aggregating & Merging

**`groupby()` summarizes rows per group, and `merge()` combines tables like a SQL join.**

```python
import pandas as pd

sales = pd.DataFrame({
    "city_id": [1, 1, 2, 9],
    "amount": [100, 300, 50, 20],
})
cities = pd.DataFrame({"city_id": [1, 2], "city": ["Dhaka", "Sylhet"]})

merged = sales.merge(
    cities,
    on="city_id",
    how="left",
    validate="many_to_one",     # raises if cities has duplicate ids
    indicator=True,             # shows which rows found a partner
)

print("without city:", (merged["_merge"] == "left_only").sum())

summary = (
    merged.groupby("city", dropna=False)
    .agg(total=("amount", "sum"), orders=("amount", "size"))
    .reset_index()
)
print(summary)
```

Output:

```text
without city: 1
     city  total  orders
0   Dhaka    400       2
1  Sylhet     50       1
2     NaN     20       1
```

### ⚠️ Join explosions

If the key is duplicated on **both** sides, every combination is produced and totals become too large. `validate=` turns this silent error into an exception.

---

# 🧱 12. Processing Large Files in Chunks

**With `chunksize`, pandas returns an iterator of smaller DataFrames, so that a file larger than memory can be processed.**

```python
import io
from collections import Counter

import pandas as pd

csv_text = "city,amount\n" + "Dhaka,10\nSylhet,5\n" * 500

totals = Counter()

for chunk in pd.read_csv(io.StringIO(csv_text), chunksize=300):
    # Aggregate each chunk, keep only the small intermediate result.
    totals.update(chunk.groupby("city")["amount"].sum().to_dict())

print({city: int(total) for city, total in totals.items()})
```

Output:

```text
{'Dhaka': 5000, 'Sylhet': 2500}
```

Sums and counts can be combined from chunks. A median or an exact distinct count cannot be combined this way.

---

# 📦 13. File Formats — CSV vs Parquet

**Parquet is a compressed, column-based format that stores types; it is the standard for analytical data.**

| | CSV | JSON Lines | Parquet |
|---|---|---|---|
| Human-readable | Yes | Yes | No |
| Stores types | No | Partly | Yes |
| Nested data | No | Yes | Yes |
| Size | Large | Larger | Small |
| Read only some columns | No | No | Yes |
| Use for | Exchange with people | Events, raw data | Storage and analytics |

```python
import pandas as pd

data = pd.DataFrame({
    "day": pd.to_datetime(["2026-01-01", "2026-01-02"]),
    "city": ["Dhaka", "Sylhet"],
    "amount": [100, 50],
})

data.to_parquet("sales.parquet", index=False)      # requires pyarrow

# Read only the column that is needed; types are preserved.
print(pd.read_parquet("sales.parquet", columns=["amount"])["amount"].sum())
print(pd.read_parquet("sales.parquet")["day"].dtype.kind)
```

Output:

```text
150
M
```

(`M` is the code for a date-time type.)

### Partitioning

```text
sales/
├── date=2026-01-01/part-0.parquet
├── date=2026-01-02/part-0.parquet
└── date=2026-01-03/part-0.parquet
```

A query for one day reads only one folder. Avoid thousands of tiny files: opening them costs more than reading them.

---

# 🚚 14. Batch Processing

**Batch processing handles data in groups at planned times, while stream processing handles each event shortly after it happens.**

| | Batch | Streaming |
|---|---|---|
| Delay | Minutes to hours | Seconds or less |
| Complexity | Lower | Higher |
| Example | Daily sales report | Fraud detection |
| Tools | Python, pandas, Spark, Airflow | Kafka, Flink, Spark Structured Streaming |

Start with batch. Use streaming only when the result is really needed within seconds.

### Loading in batches

```python
import sqlite3
from itertools import islice


def batches(rows, size):
    iterator = iter(rows)
    while batch := list(islice(iterator, size)):
        yield batch


connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE numbers (value INTEGER)")

rows = ((number,) for number in range(2_500))     # generated lazily

for batch in batches(rows, size=1_000):
    # One transaction per batch: fast, with limited memory use.
    with connection:
        connection.executemany("INSERT INTO numbers VALUES (?)", batch)
    print("loaded", len(batch))
```

Output:

```text
loaded 1000
loaded 1000
loaded 500
```

---

# 🗄️ 15. Database Data Pipelines

**A database pipeline usually loads new data into a staging table and then updates the final table in one transaction.**
Readers never see half-finished data.

```text
        Extract rows
             ↓
 Load into a staging table
             ↓
Validate inside the database
             ↓
UPSERT into the final table
             ↓
           COMMIT
```

### Idempotent loading with UPSERT

```python
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE products (id INTEGER PRIMARY KEY, price INTEGER)")


def load(rows):
    with connection:
        connection.executemany(
            """
            INSERT INTO products (id, price) VALUES (?, ?)
            ON CONFLICT (id) DO UPDATE SET price = excluded.price
            """,
            rows,
        )


load([(1, 10), (2, 20)])
load([(1, 10), (2, 20)])      # rerun after a "failure": no duplicates
load([(2, 25), (3, 30)])      # update one row and insert another

print(connection.execute("SELECT * FROM products").fetchall())
```

Output:

```text
[(1, 10), (2, 25), (3, 30)]
```

### Three idempotent strategies

```text
UPSERT by key               → small changes to existing rows
Delete + insert a partition → reload one complete day
Replace the whole table     → small reference data
```

A plain `INSERT` (append) is **not** idempotent.

---

# 🧯 16. Pipeline Error Handling

**Decide for every kind of error whether the pipeline should retry, skip the record, or stop.**

| Error | Example | Reaction |
|---|---|---|
| Temporary | Network timeout, locked database | Retry with backoff |
| One bad record | Invalid date in row 17 | Quarantine and continue |
| Systematic | 40 % of rows invalid, missing column | Stop and alert |
| Programming error | `AttributeError` | Stop; fix the code |

```python
class DataQualityError(Exception):
    pass


def check_error_rate(total, rejected, limit=0.05):
    if total == 0:
        raise DataQualityError("source returned no rows")

    rate = rejected / total
    if rate > limit:
        raise DataQualityError(f"{rate:.0%} of rows rejected (limit {limit:.0%})")

    return rate


print(check_error_rate(1000, 10))

for total, rejected in [(0, 0), (100, 40)]:
    try:
        check_error_rate(total, rejected)
    except DataQualityError as error:
        print(error)
```

Output:

```text
0.01
source returned no rows
40% of rows rejected (limit 5%)
```

An **empty** source is suspicious. Without this check, a pipeline can replace a good table with nothing and report success.

---

# 🪵 17. Pipeline Logging

**A pipeline should log what it read, rejected, and wrote, how long it took, and which run it was.**

```python
import logging
import sys
import time
from contextlib import contextmanager

logging.basicConfig(level="INFO", stream=sys.stdout, format="%(levelname)s %(message)s")
logger = logging.getLogger("pipeline")


@contextmanager
def step(run_id, name):
    start = time.perf_counter()
    counts = {}
    try:
        yield counts
    except Exception:
        logger.error("run=%s step=%s status=failed", run_id, name)
        raise
    else:
        details = " ".join(f"{key}={value}" for key, value in counts.items())
        logger.info("run=%s step=%s status=ok %s", run_id, name, details)
        logger.debug("duration %.3f", time.perf_counter() - start)


with step("2026-01-31", "clean") as counts:
    rows = [1, None, 3]
    result = [row for row in rows if row is not None]
    counts.update(rows_in=len(rows), rows_out=len(result))
```

Output:

```text
INFO run=2026-01-31 step=clean status=ok rows_in=3 rows_out=2
```

`rows_in = rows_out + rejected` must always be true. If the numbers do not add up, data was lost silently.

---

# ✅ 18. Data Quality Checks

**Validation examines single rows; quality checks examine the dataset as a whole.**

| Dimension | Example check |
|---|---|
| Completeness | Are required columns filled? |
| Uniqueness | Is the key unique? |
| Validity | Are values in the allowed range? |
| Consistency | Does the total equal the sum of the parts? |
| Freshness | Is the newest row from today? |
| Volume | Is the row count similar to yesterday? |

```python
import pandas as pd

data = pd.DataFrame({
    "id": [1, 2, 2],
    "amount": [100, None, -5],
    "day": pd.to_datetime(["2026-01-30", "2026-01-31", "2026-01-31"]),
})


def quality_report(df, today):
    checks = {
        "id is unique": df["id"].is_unique,
        "amount is complete": df["amount"].notna().all(),
        "amount is not negative": (df["amount"].dropna() >= 0).all(),
        "data is fresh": df["day"].max() >= today,
        "has rows": len(df) > 0,
    }
    return {name: bool(passed) for name, passed in checks.items()}


for name, passed in quality_report(data, pd.Timestamp("2026-01-31")).items():
    print("PASS" if passed else "FAIL", name)
```

Output:

```text
FAIL id is unique
FAIL amount is complete
FAIL amount is not negative
PASS data is fresh
PASS has rows
```

Tools such as Great Expectations, Pandera, and dbt tests provide the same idea with reports.

---

# 🗓️ 19. Orchestration

**An orchestrator starts pipeline steps at the right time and in the right order, repeats failed steps, and shows their state.**
Apache Airflow, Dagster, and Prefect are common. Steps form a **DAG**: a directed acyclic graph, which means arrows without circles.

```text
extract_orders ──┐
                 ├──→ join ──→ quality_check ──→ publish
extract_users  ──┘
```

Python can compute a valid order itself:

```python
from graphlib import TopologicalSorter

# step: the steps it depends on
dag = {
    "join": {"extract_orders", "extract_users"},
    "quality_check": {"join"},
    "publish": {"quality_check"},
}

order = list(TopologicalSorter(dag).static_order())

print(sorted(order[:2]), order[2:])
```

Output:

```text
['extract_orders', 'extract_users'] ['join', 'quality_check', 'publish']
```

### When is cron enough?

One or two independent scripts: use cron or the Windows Task Scheduler. Many dependent steps, retries, and reruns for past dates (**backfill**): use an orchestrator.

---

# ☁️ 20. Boto3 & AWS Automation

**Boto3 is the official AWS library for Python; it lets a program control AWS services such as S3 (file storage).**
Install it with `python -m pip install boto3`. The following code needs an AWS account and an existing bucket.

### Credentials

```text
Never write access keys in the code.
Boto3 searches in this order (simplified):
1. Environment variables
2. ~/.aws/credentials and config (created by "aws configure" or SSO)
3. The IAM role of the server, container, or Lambda function ← best in AWS
```

### S3: upload, list, download

```py
import boto3
from botocore.exceptions import ClientError

s3 = boto3.client("s3")

# Upload a file. Large files are split automatically.
s3.upload_file("sales.parquet", "my-bucket", "sales/date=2026-01-31/data.parquet")

# List objects. A paginator is needed, because one call returns
# at most 1,000 objects.
paginator = s3.get_paginator("list_objects_v2")
for page in paginator.paginate(Bucket="my-bucket", Prefix="sales/"):
    for item in page.get("Contents", []):
        print(item["Key"], item["Size"])

# Download, and handle a missing object.
try:
    s3.download_file("my-bucket", "sales/missing.parquet", "local.parquet")
except ClientError as error:
    if error.response["Error"]["Code"] == "404":
        print("object does not exist")
    else:
        raise
```

### Useful services for data engineers

| Service | Purpose |
|---|---|
| S3 | Object storage, data lake |
| Lambda | Run a function when something happens |
| Glue | Managed Spark jobs and a data catalogue |
| Athena | SQL directly on files in S3 |
| RDS / Redshift | Relational database / warehouse |
| SQS / SNS | Queues / notifications |
| Secrets Manager | Passwords and tokens |

### Keep AWS behind a small interface

```python
from pathlib import Path


# The pipeline only needs put() and get(). In production the same two
# methods call boto3; tests and laptops use a folder.
class LocalStorage:

    def __init__(self, root):
        self._root = Path(root)

    def put(self, key, data: bytes):
        path = self._root / key
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

    def get(self, key) -> bytes:
        return (self._root / key).read_bytes()


storage = LocalStorage("bucket")
storage.put("sales/date=2026-01-31/data.csv", b"id,amount\n1,100\n")
print(storage.get("sales/date=2026-01-31/data.csv").decode())
```

Output:

```text
id,amount
1,100
```

### Cost and safety

```text
Give the role only the permissions it needs
Keep buckets private
Delete test resources; many services cost money while idle
Set a budget alert
```

---

# 🧪 21. Complete Practical Example — End-to-End Pipeline

The pipeline reads a raw CSV file, validates it, loads the good rows into SQLite, stores the rejected rows, and creates a summary. It can be repeated safely for the same day.

```python
import csv
import json
import logging
import sqlite3
import sys
from contextlib import closing
from dataclasses import astuple, dataclass
from datetime import date
from pathlib import Path

logger = logging.getLogger("sales_pipeline")


class PipelineError(Exception):
    """The run must stop, because its result would be unreliable."""


@dataclass(frozen=True)
class Sale:
    id: int
    day: str
    city: str
    amount: int


# ---------- Extract ----------
def extract(path):
    with open(path, newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        # A missing column is a systematic error: stop immediately.
        missing = {"id", "day", "city", "amount"} - set(reader.fieldnames or [])
        if missing:
            raise PipelineError(f"missing columns: {sorted(missing)}")

        yield from reader


# ---------- Transform ----------
def transform_row(row):
    amount = int(row["amount"].replace(",", ""))
    if amount < 0:
        raise ValueError("amount is negative")

    city = row["city"].strip().title()
    if not city:
        raise ValueError("city is missing")

    return Sale(int(row["id"]), date.fromisoformat(row["day"]).isoformat(), city, amount)


def transform(rows, day):
    sales, rejected = {}, []

    for row in rows:
        try:
            sale = transform_row(row)
            if sale.day != day:
                raise ValueError(f"wrong day: {sale.day}")
            sales[sale.id] = sale          # the last row for an id wins
        except ValueError as error:
            rejected.append({"row": row, "error": str(error)})

    return list(sales.values()), rejected


def check_quality(sales, rejected, max_error_rate):
    total = len(sales) + len(rejected)
    if not sales:
        raise PipelineError("no valid rows")
    if len(rejected) / total > max_error_rate:
        raise PipelineError(f"{len(rejected)} of {total} rows rejected")


# ---------- Load ----------
def load(connection, sales, day):
    connection.execute(
        "CREATE TABLE IF NOT EXISTS sales "
        "(id INTEGER PRIMARY KEY, day TEXT, city TEXT, amount INTEGER)"
    )
    # Delete + insert in one transaction makes the run idempotent.
    with connection:
        connection.execute("DELETE FROM sales WHERE day = ?", (day,))
        connection.executemany(
            "INSERT INTO sales VALUES (?, ?, ?, ?)", [astuple(sale) for sale in sales]
        )


def save_rejected(folder, rejected, day):
    path = Path(folder) / f"rejected-{day}.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(item) + "\n" for item in rejected), encoding="utf-8")
    return path


# ---------- Orchestrate ----------
def run(source, database, day, max_error_rate=0.5):
    logger.info("day=%s step=start", day)

    sales, rejected = transform(extract(source), day)
    logger.info("step=transform valid=%d rejected=%d", len(sales), len(rejected))

    save_rejected("quarantine", rejected, day)
    check_quality(sales, rejected, max_error_rate)

    with closing(sqlite3.connect(database)) as connection:
        load(connection, sales, day)
        logger.info("step=load rows=%d", len(sales))

        return connection.execute(
            "SELECT city, SUM(amount) FROM sales WHERE day = ? GROUP BY city ORDER BY city",
            (day,),
        ).fetchall()


def main():
    logging.basicConfig(level="INFO", stream=sys.stdout, format="%(levelname)s %(message)s")

    Path("daily.csv").write_text(
        "id,day,city,amount\n"
        '1,2026-01-31,dhaka,"1,200"\n'
        "2,2026-01-31, Sylhet ,300\n"
        "3,2026-01-31,Dhaka,oops\n"
        "4,2026-01-30,Dhaka,50\n"
        "5,2026-01-31,DHAKA,100\n",
        encoding="utf-8",
    )

    try:
        first = run("daily.csv", "warehouse.db", "2026-01-31")
        second = run("daily.csv", "warehouse.db", "2026-01-31")
    except PipelineError as error:
        logger.error("pipeline stopped: %s", error)
        raise SystemExit(1)

    print(second)
    print("same result after a rerun:", first == second)


if __name__ == "__main__":
    main()
```

Output:

```text
INFO day=2026-01-31 step=start
INFO step=transform valid=3 rejected=2
INFO step=load rows=3
INFO day=2026-01-31 step=start
INFO step=transform valid=3 rejected=2
INFO step=load rows=3
[('Dhaka', 1300), ('Sylhet', 300)]
same result after a rerun: True
```

### Concepts Used

```text
Generator-based extraction
Pure transformation functions
Quarantine with reasons
Quality gate before loading
Transaction and idempotent load
Structured log messages
Non-zero exit code on failure
```

---

# ⚠️ 22. Common Mistakes

```text
❌ Appending data, so that a rerun creates duplicates
❌ Dropping bad rows silently
❌ Reporting success for an empty source
❌ Letting pandas guess the types of IDs and phone numbers
❌ Local times without a time zone; store UTC
❌ Looping over DataFrame rows instead of using columns
❌ Joining on keys that are not unique
❌ Loading everything into memory
❌ Saving the watermark before the data
❌ Changing the raw data
❌ float for money
❌ Credentials in the pipeline code
```

### Row loops vs column operations

```python
from time import perf_counter

import numpy as np
import pandas as pd

data = pd.DataFrame({"a": np.arange(20_000), "b": 2})

start = perf_counter()
slow = [row["a"] * row["b"] for _, row in data.iterrows()]
slow_time = perf_counter() - start

start = perf_counter()
fast = data["a"] * data["b"]
fast_time = perf_counter() - start

print(slow == fast.tolist(), "much faster:", fast_time * 10 < slow_time)
```

Output:

```text
True much faster: True
```

---

# 🌍 23. Real-Life Project Applications

```text
E-commerce
→ Daily orders from several shops into one warehouse

Finance
→ Reconcile payments between systems

AI / ML
→ Training datasets with known quality and version

IoT
→ Sensor data cleaned and aggregated per hour

Marketing
→ Combine data from several advertising APIs

Public data
→ Scheduled download, cleaning, and publication
```

---

# 🎤 24. Interview Perspective

### ETL vs ELT?

ETL transforms before loading; ELT loads raw data and transforms it inside the warehouse.

### What is idempotency, and how do you achieve it?

Repeating a run gives the same final state. Use UPSERT by key, or delete and insert one partition in a transaction.

### How do you handle bad records?

Validate each row, send invalid rows with the reason to quarantine, and stop if the error rate exceeds a limit.

### How do you process a file larger than memory?

Stream it with generators, use pandas chunks, convert it to Parquet, push the work into a database, or use Spark.

### Why Parquet instead of CSV?

It is compressed, typed, and column-based, so queries read less data.

### Full load vs incremental load?

A full load replaces everything: simple but slow. An incremental load processes changes since a watermark: fast, but it must handle late and deleted rows.

### What is a data quality check?

A rule about the whole dataset, such as uniqueness, freshness, or expected volume.

### When would you use Spark?

When the data or the calculation no longer fits on one machine. For smaller data, pandas, Polars, or SQL is simpler and often faster.

---

# 🧪 25. Final Self-Test — 35 Questions

> **Rule:** Close the notes and answer from memory.

```text
1. What does a data engineer do?

2. Explain ETL and ELT.

3. What are the raw, cleaned, and curated layers?

4. Why keep raw data unchanged?

5. What does idempotent mean for a pipeline?

6. Name five typical CSV problems.

7. What does the encoding utf-8-sig solve?

8. Why is JSON Lines better than a large JSON array?

9. What does an API source need besides a GET request?

10. What is a watermark?

11. When may the watermark be saved?

12. Which changes does an incremental load miss?

13. Why is 03/04/2026 a problem?

14. How do you keep only the newest version of a record?

15. What is a quarantine?

16. Why collect all errors of a row instead of the first?

17. Why should dtype be given to read_csv()?

18. What is the difference between int64 and Int64 in pandas?

19. What does errors="coerce" do?

20. What does validate= do in merge()?

21. What is a join explosion?

22. How do you process a CSV file in chunks?

23. Which aggregations cannot be combined from chunks?

24. Name three advantages of Parquet.

25. What is partitioning?

26. Compare batch and streaming.

27. What is a staging table?

28. Name three idempotent loading strategies.

29. Which errors are retried, skipped, or fatal?

30. Why is an empty source dangerous?

31. Which numbers should every step log?

32. Name five data quality dimensions.

33. What is a DAG, and what does an orchestrator do?

34. Where should AWS credentials come from?

35. Why put cloud storage behind a small interface?
```

---

# 🏋️ 26. Practice Problems

```text
1. Write a function that normalizes Bangladeshi phone numbers:
   "+880 1712-345678", "01712345678", "8801712345678"
   → "+8801712345678". Invalid input raises ValueError.
2. Given yesterday's and today's rows (dict id → row), return the
   ids that were added, removed, and changed.
3. Use pandas to calculate, per city, the share of total sales in %.
4. Write a volume check: warn when today's count differs by more than
   30 % from the average of the last days.
```

### Solutions

```python
import re

import pandas as pd


# 1. Keep the digits, then check the shape.
def normalize_phone(text):
    digits = re.sub(r"\D", "", text)
    digits = digits.removeprefix("88")
    if not re.fullmatch(r"01[3-9]\d{8}", digits):
        raise ValueError(f"invalid phone number: {text!r}")
    return "+88" + digits


numbers = ["+880 1712-345678", "01712345678", "8801712345678"]
print({normalize_phone(number) for number in numbers})


# 2. Set operations on the keys.
def compare(old, new):
    return {
        "added": sorted(new.keys() - old.keys()),
        "removed": sorted(old.keys() - new.keys()),
        "changed": sorted(key for key in old.keys() & new.keys() if old[key] != new[key]),
    }


print(compare({1: "a", 2: "b", 3: "c"}, {2: "b", 3: "C", 4: "d"}))

# 3. One grouped sum divided by the total.
sales = pd.DataFrame({"city": ["Dhaka", "Sylhet", "Dhaka"], "amount": [60, 20, 20]})
totals = sales.groupby("city")["amount"].sum()
print((totals / totals.sum() * 100).round(1).to_dict())


# 4. Compare with the recent average.
def volume_ok(history, today, tolerance=0.3):
    average = sum(history) / len(history)
    return abs(today - average) / average <= tolerance


print(volume_ok([100, 110, 90], 120), volume_ok([100, 110, 90], 20))
```

Output:

```text
{'+8801712345678'}
{'added': [4], 'removed': [1], 'changed': [3]}
{'Dhaka': 80.0, 'Sylhet': 20.0}
True False
```

---

# ⚡ 27. Quick Revision

```text
INGEST
→ Bring data in, unchanged

ETL
→ Transform, then load

ELT
→ Load, then transform

RAW LAYER
→ Never modified

WATERMARK
→ Where the last run stopped

VALIDATION
→ Is this row correct?

QUALITY CHECK
→ Is this dataset plausible?

QUARANTINE
→ Bad rows plus reasons

IDEMPOTENT
→ Safe to run again

UPSERT
→ Insert or update by key

PARQUET
→ Compressed, typed, column-based

PARTITION
→ One folder per day

DAG
→ Steps and dependencies

BACKFILL
→ Run again for past dates
```

---

# 🧠 28. Final Mental Model

```text
Source
  │ extract (timeout, retry, pagination)
  ↓
Raw storage ──────────── never changed
  │ clean + validate
  ├──→ Quarantine (row + reason)
  ↓
Quality gate ── fails ──→ stop + alert
  │ passes
  ↓
Idempotent load (transaction)
  │
  ↓
Curated tables ──→ dashboards · ML · applications

Every step: log rows_in, rows_out, rejected, duration
```

---

# ✅ 29. Chapter Completion Checklist

```text
FOUNDATION
☐ ETL and ELT
☐ Data layers
☐ Pipeline properties
☐ Idempotency

INGESTION
☐ CSV
☐ JSON and JSONL
☐ API
☐ Incremental load and watermark

TRANSFORMATION
☐ Types
☐ Missing values
☐ Deduplication
☐ Row validation
☐ Quarantine

PANDAS
☐ Explicit dtypes
☐ Cleaning chain
☐ groupby
☐ Validated merge
☐ Chunks
☐ Parquet

PIPELINES
☐ Batch loading
☐ UPSERT
☐ Error strategy
☐ Logging
☐ Quality checks
☐ Orchestration

CLOUD
☐ Boto3 credentials
☐ S3 upload, list, download
☐ Storage interface

REVISION
☐ I solved the practice problems.
☐ I can answer the 35 self-test questions.
```

---

# 🚀 Next Chapter

```text
16. Testing & Debugging
        ↓
17. Professional Python Engineering
        ↓
18. Python for Data Engineering
        ↓
19. Python for AI & Machine Learning
```

> **Detailed learning:** `18_Data_Engineering_Python.md`
>
> **Next revision:** `18_Revision_Data_Engineering_Python.md`
>
> **Next chapter:** `19_AI_ML_Python.md`

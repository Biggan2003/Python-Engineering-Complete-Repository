# 🐍 Python Engineering — 18. Revision: Python for Data Engineering

> **Purpose:** Quick but concept-rich revision of reliable data pipelines.
>
> Read this file after completing `18_Data_Engineering_Python.md`.
>
> **Rule:** Understand the concept first, then scan the code.

---

# 🧭 Complete Mental Map

```text
Data Engineering
│
├── ETL & ELT
├── Ingestion
│   ├── CSV
│   ├── JSON / JSONL
│   ├── APIs
│   └── Incremental Loading
│
├── Cleaning
├── Validation & Quarantine
├── pandas
├── File Formats
├── Loading & Idempotency
├── Error Handling & Logging
├── Quality Checks
├── Orchestration
└── AWS & Boto3
```

---

# 🔄 01. ETL vs ELT

```text
ETL → transform before loading (Python, Spark)
ELT → load raw, transform in the warehouse (SQL, dbt)

Raw → Cleaned → Curated
```

---

# 🏅 02. A Good Pipeline Is

```text
Idempotent · Restartable · Observable · Validated · Incremental
```

---

# 📥 03. Ingestion

| Source | Watch out for |
|---|---|
| CSV | Everything is text; encoding; delimiter; leading zeros |
| JSONL | One object per line; skip and report broken lines |
| API | Pagination, timeout, retry, rate limit |

Save the raw data first.

---

# ➕ 04. Incremental Loading

```text
new rows = rows with updated_at > watermark
Save the watermark only after a successful load
Problem cases: late rows, deleted rows
```

---

# 🧹 05. Cleaning

One small pure function per rule.

```python
def clean_amount(text):
    text = text.strip().replace(",", "")
    return int(text) if text else None


print(clean_amount(" 1,250 "), clean_amount(""))  # 1250 None
```

---

# 🛡️ 06. Validation and Quarantine

```python
rows = [{"id": "1"}, {"id": "x"}]
valid, quarantine = [], []

for row in rows:
    try:
        valid.append(int(row["id"]))
    except ValueError as error:
        quarantine.append((row, str(error)))

print(valid, len(quarantine))  # [1] 1
```

Never drop bad rows silently: `rows_in = valid + rejected`.

---

# 🐼 07. pandas Essentials

```python
import io

import pandas as pd

text = "id,city,amount\n01, dhaka,100\n01,Dhaka,150\n02,sylhet,bad\n"

data = (
    pd.read_csv(io.StringIO(text), dtype={"id": "string"})
    .assign(
        city=lambda df: df["city"].str.strip().str.title(),
        amount=lambda df: pd.to_numeric(df["amount"], errors="coerce"),
    )
    .dropna(subset=["amount"])
    .drop_duplicates("id", keep="last")
)

print(data.to_dict("records"))
```

Output:

```text
[{'id': '01', 'city': 'Dhaka', 'amount': 150.0}]
```

```text
dtype=        → do not let pandas guess IDs
merge(validate="many_to_one") → detects duplicate keys
chunksize=    → files larger than memory
Column operations, not iterrows()
```

---

# 📦 08. CSV vs Parquet

```text
CSV     → readable, no types, large
Parquet → typed, compressed, reads only the needed columns
Partition by date; avoid thousands of tiny files
```

---

# 🗄️ 09. Idempotent Loading

```python
import sqlite3

connection = sqlite3.connect(":memory:")
connection.execute("CREATE TABLE t (id INTEGER PRIMARY KEY, v INTEGER)")
sql = "INSERT INTO t VALUES (?, ?) ON CONFLICT (id) DO UPDATE SET v = excluded.v"

for _ in range(2):                     # running twice changes nothing
    with connection:
        connection.executemany(sql, [(1, 10), (2, 20)])

print(connection.execute("SELECT COUNT(*) FROM t").fetchone()[0])  # 2
```

```text
UPSERT by key · delete + insert a partition · replace the table
```

---

# 🧯 10. Error Strategy

| Error | Reaction |
|---|---|
| Temporary | Retry with backoff |
| Bad record | Quarantine |
| Many bad records, empty source | Stop and alert |
| Bug | Stop and fix |

---

# ✅ 11. Data Quality

```text
Completeness · Uniqueness · Validity · Consistency · Freshness · Volume
```

---

# 🗓️ 12. Orchestration

A **DAG** describes steps and dependencies. Airflow, Dagster, and Prefect schedule, retry, and backfill. One simple script only needs cron.

---

# ☁️ 13. Boto3

```text
s3 = boto3.client("s3")
s3.upload_file(local, bucket, key)
s3.download_file(bucket, key, local)
s3.get_paginator("list_objects_v2")   → more than 1,000 objects
```

Credentials come from the environment, `~/.aws`, or an IAM role — never from code.

---

# 🚫 14. Common Mistakes

```text
❌ Append-only loads that duplicate on a rerun
❌ Success message for zero rows
❌ Wrong guessed types
❌ Duplicate join keys
❌ Local time without a zone
❌ Watermark saved too early
```

---

# 🎤 15. Interview Quick Fire

```text
Q: How do you make a load idempotent?
A: UPSERT, or delete and insert one partition in a transaction.

Q: How do you process 100 GB on a small machine?
A: Stream, chunk, use Parquet or a database; else Spark.

Q: Validation or quality check?
A: One row, or the whole dataset.

Q: Batch or streaming?
A: Batch unless seconds matter.

Q: What is a backfill?
A: Running the pipeline again for past dates.
```

---

# 🧪 16. Final Self-Test

```text
1. Draw ETL and ELT.

2. Explain the three data layers.

3. Why is idempotency essential?

4. List CSV problems and solutions.

5. How does incremental loading work, and what can it miss?

6. Write a cleaning function with a clear error.

7. What belongs in a quarantine record?

8. Why set dtype in read_csv?

9. How do you detect a join explosion?

10. Process a large CSV file in chunks.

11. When is Parquet the better choice?

12. Write an UPSERT.

13. Which errors stop the pipeline?

14. What should each step log?

15. Name six quality dimensions.

16. What does an orchestrator add to cron?
```

---

# ⚡ 17. One-Minute Revision

```text
EXTRACT
→ Keep the raw data

TRANSFORM
→ Small pure functions

VALIDATE
→ Quarantine with reason

CHECK
→ Quality gate

LOAD
→ Idempotent, in a transaction

LOG
→ Rows in, out, rejected
```

---

# ✅ 18. Chapter Completion Checklist

```text
DATA ENGINEERING
☐ ETL / ELT
☐ Ingestion
☐ Incremental loading
☐ Cleaning
☐ Validation
☐ pandas
☐ Parquet
☐ Idempotent loading
☐ Error strategy
☐ Logging
☐ Quality checks
☐ Orchestration
☐ Boto3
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
18. Revision — Python for Data Engineering
        ↓
19. Python for AI & Machine Learning
```

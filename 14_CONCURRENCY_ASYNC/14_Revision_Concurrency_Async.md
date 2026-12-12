# 🐍 Python Engineering — 14. Revision: Concurrency & Asynchronous Python

> **Purpose:** Quick but concept-rich revision of threads, processes, and `asyncio`.
>
> Read this file after completing `14_Concurrency_Async.md`.
>
> **Rule:** Understand the concept first, then scan the code.

---

# 🧭 Complete Mental Map

```text
Concurrency & Async
│
├── Concurrency vs Parallelism
├── I/O-Bound vs CPU-Bound
├── GIL
├── Threading
│   ├── Race Conditions
│   ├── Locks
│   ├── Queues
│   └── ThreadPoolExecutor
│
├── Multiprocessing
│   └── ProcessPoolExecutor
│
└── asyncio
    ├── async / await
    ├── Event Loop
    ├── Tasks & TaskGroup
    ├── Timeouts
    └── Semaphores
```

---

# 🧠 01. Concurrency vs Parallelism

```text
Concurrency → several tasks in progress (switching)
Parallelism → several tasks running at the same instant (several cores)
```

---

# ⏳ 02. The Most Important Question

| Task type | Waits or calculates? | Tool |
|---|---|---|
| I/O-bound | Waits | `asyncio` or threads |
| CPU-bound | Calculates | Processes (or NumPy) |

---

# 🔐 03. GIL

One thread at a time executes Python bytecode in standard CPython.

```text
I/O waiting      → GIL released → threads help
Pure calculation → GIL held     → threads do not help
Shared data      → still needs a lock
```

---

# 🏁 04. Race Condition and Lock

`counter += 1` = read + add + write. Another thread may run in between.

```python
import threading

total = 0
lock = threading.Lock()


def add():
    global total
    for _ in range(1000):
        with lock:
            total += 1


threads = [threading.Thread(target=add) for _ in range(4)]
[thread.start() for thread in threads]
[thread.join() for thread in threads]

print(total)  # 4000
```

---

# 💀 05. Deadlock

Threads wait for each other forever. Prevent it: fixed lock order, short locked sections, timeouts, queues.

---

# 🏊 06. ThreadPoolExecutor

```python
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=4) as pool:
    print(list(pool.map(str.upper, ["a", "b"])))  # ['A', 'B']
```

- `map()` keeps the input order.
- `submit()` returns a **future**; errors appear at `future.result()`.

---

# 🏭 07. ProcessPoolExecutor

```python
# cpu.py
from concurrent.futures import ProcessPoolExecutor


def heavy(n):
    return sum(range(n))


if __name__ == "__main__":
    with ProcessPoolExecutor() as pool:
        print(list(pool.map(heavy, [10, 100])))  # [45, 4950]
```

```text
Needs the __main__ guard
Functions and data must be picklable
Memory is not shared
```

---

# 🎬 08. `async` / `await`

```python
import asyncio


async def fetch(name):
    await asyncio.sleep(0.01)
    return name


async def main():
    print(await asyncio.gather(fetch("a"), fetch("b")))


asyncio.run(main())
```

Output:

```text
['a', 'b']
```

```text
Calling a coroutine function → coroutine object, nothing runs
await                        → pause here, others may run
create_task()                → start running concurrently
asyncio.run()                → once, at the entry point
```

---

# 🧺 09. TaskGroup, Timeout, Semaphore

```python
import asyncio


async def job(number, semaphore):
    async with semaphore:                  # limit concurrency
        async with asyncio.timeout(1):     # never wait forever
            await asyncio.sleep(0.01)
            return number * 2


async def main():
    semaphore = asyncio.Semaphore(2)
    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(job(n, semaphore)) for n in range(3)]
    print([task.result() for task in tasks])


asyncio.run(main())
```

Output:

```text
[0, 2, 4]
```

If one task fails, `TaskGroup` cancels the others and raises an `ExceptionGroup`.

---

# 🧱 10. Blocking Code

```text
time.sleep() / requests.get() in async def → the whole loop stops

Fix: an async library, or await asyncio.to_thread(function)
```

---

# ⚖️ 11. Comparison

| | Threads | Processes | asyncio |
|---|---|---|---|
| Best for | Some blocking I/O | CPU work | Very much I/O |
| Memory | Shared | Separate | Shared |
| Danger | Races, deadlocks | Pickling cost | Blocking the loop |
| Switching | Anytime | Anytime | Only at `await` |

---

# 🚫 12. Common Mistakes

```text
❌ Threads for pure calculation
❌ Shared state without a lock
❌ No __main__ guard
❌ Missing await
❌ Blocking call in a coroutine
❌ Unlimited tasks
❌ No timeout
❌ Ignored futures
```

---

# 🎤 13. Interview Quick Fire

```text
Q: Is asyncio multithreaded?
A: No. One thread, cooperative switching.

Q: Why not threads for CPU work?
A: The GIL lets only one thread run bytecode at a time.

Q: gather() or TaskGroup?
A: TaskGroup when failure should cancel the rest.

Q: What is a future?
A: An object for a result that is not ready yet.

Q: What does a semaphore do?
A: It limits how many tasks enter at once.
```

---

# 🧪 14. Final Self-Test

```text
1. Explain concurrency and parallelism with an everyday example.

2. Classify: API call, image resize, database query, hashing.

3. Explain the GIL in two sentences.

4. Show how an update is lost in a race.

5. How does a lock solve it?

6. Describe a deadlock and two ways to prevent it.

7. When does an exception in a future appear?

8. Why is the __main__ guard needed?

9. What cannot be pickled?

10. What does calling an async function return?

11. Why is "await a(); await b()" sequential?

12. Write a TaskGroup example.

13. Add a timeout to an awaited call.

14. Limit 1,000 requests to 10 at a time.

15. Run a blocking function from async code.

16. Choose a model for: scraper, video encoder, chat server.
```

---

# ⚡ 15. One-Minute Revision

```text
I/O
→ asyncio or threads

CPU
→ processes

LOCK
→ Protect shared data

QUEUE
→ Pass data safely

AWAIT
→ Let others run

TASK
→ Run concurrently

TIMEOUT
→ Always

SEMAPHORE
→ Limit
```

---

# ✅ 16. Chapter Completion Checklist

```text
CONCURRENCY
☐ Concurrency vs parallelism
☐ I/O vs CPU
☐ GIL
☐ Threads
☐ Locks
☐ Deadlocks
☐ Queues
☐ Executors
☐ Processes
☐ async / await
☐ Tasks
☐ Timeouts
☐ Semaphores
☐ Choosing a model
```

---

# 🚀 Next Chapter

```text
12. Modern Python Features
        ↓
13. Context Managers
        ↓
14. Concurrency & Asynchronous Python
        ↓
14. Revision — Concurrency & Asynchronous Python
        ↓
15. Database & API Programming
```

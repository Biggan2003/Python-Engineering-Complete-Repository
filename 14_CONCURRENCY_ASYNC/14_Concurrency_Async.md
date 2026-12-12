# 🐍 Python Engineering — 14. Concurrency & Asynchronous Python

> **Purpose:** Learn how a Python program can make progress on several tasks, and how to choose correctly between threads, processes, and `asyncio`.
>
> This chapter moves from concurrency and parallelism to the GIL, threads, race conditions, locks, executors, multiprocessing, and then to coroutines, tasks, the event loop, and practical `asyncio` patterns.
>
> **Important:** Concurrency adds complexity and new kinds of bugs. First write a simple version, measure it, and only then make it concurrent.

---

# 🗺️ Chapter Roadmap

```text
14. Concurrency & Asynchronous Python
│
├── 01. Foundations
│   ├── Concurrency vs Parallelism
│   ├── I/O-Bound vs CPU-Bound
│   ├── Process vs Thread vs Coroutine
│   └── Global Interpreter Lock (GIL)
│
├── 02. Threading
│   ├── Creating Threads
│   ├── Race Conditions
│   ├── Locks & Synchronization
│   ├── Deadlocks
│   ├── Queues
│   └── ThreadPoolExecutor
│
├── 03. Multiprocessing
│   ├── Process
│   ├── ProcessPoolExecutor
│   └── Sharing Data
│
├── 04. asyncio
│   ├── async / await
│   ├── Coroutines
│   ├── Event Loop
│   ├── Tasks
│   ├── gather() & TaskGroup
│   ├── Timeouts & Cancellation
│   ├── Semaphores
│   └── Blocking Code
│
└── 05. Engineering Practices
    ├── Choosing a Model
    ├── Practical Example
    └── Common Mistakes
```

---

# 🧠 01. Concurrency vs Parallelism

**Concurrency means dealing with several tasks during the same period; parallelism means executing several tasks at exactly the same moment.**
One cook preparing three dishes by switching between them is concurrent. Three cooks working at the same time are parallel.
Concurrency is about *structure*; parallelism is about *execution* and needs several CPU cores.

```text
Concurrency (one worker)
Task A  ██░░██░░██
Task B  ░░██░░██░░

Parallelism (two workers)
Task A  ██████
Task B  ██████
```

A program can be concurrent without being parallel. `asyncio` is the best example: one thread, many tasks.

---

# ⏳ 02. I/O-Bound vs CPU-Bound Tasks

**An I/O-bound task spends most of its time waiting; a CPU-bound task spends most of its time calculating.**
This distinction decides almost everything in this chapter.

| | I/O-bound | CPU-bound |
|---|---|---|
| Waits for | Network, disk, database, user | Nothing |
| Limited by | External speed | Processor speed |
| Examples | API calls, web scraping, queries | Image processing, encryption, pure-Python loops |
| Good tool | `asyncio` or threads | Processes |

### How to find out

```text
CPU usage low while the program is slow  → I/O-bound
One core at 100 %                        → CPU-bound
```

---

# 🏠 03. Process, Thread, and Coroutine

**A process is a running program with its own memory; a thread is a path of execution inside a process; a coroutine is a function that can pause and resume inside one thread.**

| | Process | Thread | Coroutine |
|---|---|---|---|
| Memory | Separate | Shared | Shared |
| Creation cost | High | Medium | Very low |
| Realistic number | About the number of cores | Tens to hundreds | Many thousands |
| Who switches | Operating system | Operating system | The code, at `await` |
| Communication | Pickled messages, queues | Shared objects + locks | Ordinary variables |
| A crash affects | Only itself | The whole process | Its own task |

---

# 🔐 04. The Global Interpreter Lock (GIL)

**The GIL is a lock in the standard CPython build that allows only one thread at a time to execute Python bytecode.**
It protects the interpreter's internal data, especially reference counts.
Threads therefore do not speed up pure-Python calculations, but they help with I/O because the GIL is **released while waiting**.

```text
Thread 1: run ─→ wait for network ─────────→ run
                 (GIL released)
Thread 2:        run ─────────→ wait ─────→
```

### Important details

```text
The GIL is a CPython detail, not part of the language.
NumPy and other C libraries often release it during heavy work.
The GIL does NOT make your own code thread-safe.
Python 3.13+ offers an optional free-threaded build without the GIL.
```

---

# 🧵 05. Threading

**A thread runs a function concurrently with the rest of the program and shares memory with it.**
`start()` begins the thread and `join()` waits until it finishes.

```python
import threading
import time


def download(name, seconds):
    time.sleep(seconds)         # waiting releases the GIL
    print(f"{name} finished")


start = time.perf_counter()

threads = [
    threading.Thread(target=download, args=("slow", 0.3)),
    threading.Thread(target=download, args=("fast", 0.1)),
]

for thread in threads:
    thread.start()

for thread in threads:
    thread.join()

elapsed = time.perf_counter() - start
print("faster than one after another:", elapsed < 0.4)
```

Output:

```text
fast finished
slow finished
faster than one after another: True
```

### ⚠️ Common Mistakes

```text
target=download()     → calls it now; pass the function itself
Forgetting join()     → the program continues before the work is done
Return values         → a Thread does not give you the result; use an executor
Exceptions            → an error in a thread does not stop the main thread
```

### Daemon threads

`Thread(..., daemon=True)` does not keep the program alive: it is stopped abruptly when the main program exits. Do not use it for work that must finish, such as writing files.

---

# 🏁 06. Race Conditions

**A race condition occurs when the result depends on the unpredictable timing of several threads.**
`counter += 1` looks like one step but is three: read, add, write. Another thread can run between them.

```text
counter = 0

Thread A reads 0
                    Thread B reads 0
Thread A writes 1
                    Thread B writes 1

Result: 1   (expected 2)
```

This example makes the timing problem visible by pausing between read and write:

```python
import threading
import time

balance = 100


def withdraw(amount):
    global balance

    current = balance              # read
    time.sleep(0.05)               # another thread runs here
    balance = current - amount     # write an outdated result


threads = [threading.Thread(target=withdraw, args=(30,)) for _ in range(2)]

for thread in threads:
    thread.start()
for thread in threads:
    thread.join()

print(balance)
```

Output:

```text
70
```

The correct balance is 40: one withdrawal was lost. Real races are rarer and therefore harder to find, because tests may pass a thousand times.

---

# 🔒 07. Locks & Synchronization

**A lock allows only one thread at a time to enter a critical section.**
Use it with `with`, so that it is always released, even after an exception.

```python
import threading
import time

balance = 100
lock = threading.Lock()


def withdraw(amount):
    global balance

    with lock:
        # Only one thread at a time can be here.
        current = balance
        time.sleep(0.05)
        balance = current - amount


threads = [threading.Thread(target=withdraw, args=(30,)) for _ in range(2)]

for thread in threads:
    thread.start()
for thread in threads:
    thread.join()

print(balance)
```

Output:

```text
40
```

| Tool | Purpose |
|---|---|
| `Lock` | One thread at a time |
| `RLock` | The same thread may acquire it again |
| `Semaphore(n)` | At most `n` threads at a time |
| `Event` | One thread signals others |
| `Condition` | Wait until something becomes true |
| `queue.Queue` | Pass data safely between threads |

### Best Practice

Protect **every** access to the shared data with the **same** lock, and keep the locked section short. Do not wait for the network while holding a lock.

---

# 💀 08. Deadlocks

**A deadlock occurs when threads wait for each other forever.**

```text
Thread 1 holds lock A and waits for lock B
Thread 2 holds lock B and waits for lock A
→ neither can continue
```

### Prevention

```text
Always acquire several locks in the same order.
Hold as few locks as possible, for as short a time as possible.
Use lock.acquire(timeout=...) when waiting forever is unacceptable.
Prefer queues over shared state.
```

```python
import threading

lock = threading.Lock()
lock.acquire()

# A second acquire would wait forever; the timeout reveals the problem.
print(lock.acquire(timeout=0.1))
lock.release()
```

Output:

```text
False
```

---

# 📮 09. Producer–Consumer with `Queue`

**`queue.Queue` is thread-safe, so threads can exchange work without explicit locks.**
A *sentinel* value such as `None` tells a worker to stop.

```python
import queue
import threading

tasks = queue.Queue(maxsize=10)     # a full queue makes the producer wait
results = queue.Queue()


def worker():
    while True:
        number = tasks.get()

        if number is None:          # sentinel: no more work
            break

        results.put(number * number)


workers = [threading.Thread(target=worker) for _ in range(3)]

for thread in workers:
    thread.start()

for number in range(5):
    tasks.put(number)

for _ in workers:
    tasks.put(None)                 # one sentinel per worker

for thread in workers:
    thread.join()

# The order of completion is not guaranteed, so sort the results.
print(sorted(results.get() for _ in range(5)))
```

Output:

```text
[0, 1, 4, 9, 16]
```

---

# 🏊 10. `ThreadPoolExecutor`

**An executor manages a group of reusable workers and returns results and exceptions to you.**
It is the recommended high-level way to use threads.

### `map()` keeps the input order

```python
import time
from concurrent.futures import ThreadPoolExecutor


def fetch(name):
    time.sleep(0.1)
    return name.upper()


start = time.perf_counter()

# Leaving the with block waits for all tasks.
with ThreadPoolExecutor(max_workers=5) as pool:
    print(list(pool.map(fetch, ["a", "b", "c", "d", "e"])))

print("about 0.1s instead of 0.5s:", time.perf_counter() - start < 0.4)
```

Output:

```text
['A', 'B', 'C', 'D', 'E']
about 0.1s instead of 0.5s: True
```

### `submit()` and `as_completed()` handle each result separately

A **future** represents a result that will be available later.

```python
import time
from concurrent.futures import ThreadPoolExecutor, as_completed


def load(page):
    time.sleep(0.1 * page)

    if page == 2:
        raise ConnectionError("server closed the connection")

    return f"page {page}"


with ThreadPoolExecutor(max_workers=3) as pool:
    futures = {pool.submit(load, page): page for page in (1, 2, 3)}

    for future in as_completed(futures):
        page = futures[future]
        try:
            print("ok   :", future.result())
        except ConnectionError as error:
            print("error:", page, error)
```

Output:

```text
ok   : page 1
error: 2 server closed the connection
ok   : page 3
```

⚠️ An exception stays hidden inside the future until you call `result()`. If you never call it, you never see the error.

---

# 🏭 11. Multiprocessing

**Multiprocessing runs code in separate processes, each with its own interpreter, memory, and GIL, so CPU-bound work can use several cores.**
The price is higher start-up time, and data must be *pickled* to travel between processes.

```python
# processes.py
import math
import os
from multiprocessing import Process, Queue


def count_primes(limit, results):
    total = sum(
        all(n % d for d in range(2, math.isqrt(n) + 1))
        for n in range(2, limit)
    )
    results.put((limit, total, os.getpid()))


# The guard is required: child processes import this file again.
if __name__ == "__main__":
    results = Queue()
    processes = [Process(target=count_primes, args=(n, results)) for n in (100, 1000)]

    for process in processes:
        process.start()

    rows = sorted(results.get() for _ in processes)

    for process in processes:
        process.join()

    print([(limit, total) for limit, total, _ in rows])
    print("different processes:", rows[0][2] != rows[1][2])
```

Output:

```text
[(100, 25), (1000, 168)]
different processes: True
```

### ⚠️ Why the `__main__` guard is required

On Windows and macOS a new process starts by importing your file again. Without the guard, every child would try to start more children. Python stops this with a `RuntimeError`.

---

# ⚙️ 12. `ProcessPoolExecutor`

**`ProcessPoolExecutor` has the same interface as the thread version but runs tasks in processes.**

```python
# pool.py
from concurrent.futures import ProcessPoolExecutor


# Must be a module-level function, because it is sent by name (pickled).
def heavy(number):
    return sum(i * i for i in range(number))


def main():
    with ProcessPoolExecutor(max_workers=2) as pool:
        print(list(pool.map(heavy, [10, 100, 1000], chunksize=1)))


if __name__ == "__main__":
    main()
```

Output:

```text
[285, 328350, 332833500]
```

### When it does not help

```text
Tiny tasks         → sending data costs more than the calculation
Huge arguments     → pickling dominates
Lambdas, locks,
open files         → cannot be pickled
```

For many small items use a larger `chunksize`, so that items travel in groups.

---

# 📡 13. Sharing Data Between Processes

**Processes do not share ordinary variables; changing a global in a child does not affect the parent.**

```python
# no_sharing.py
from multiprocessing import Process

numbers = []


def add():
    numbers.append(1)
    print("child :", numbers)


if __name__ == "__main__":
    process = Process(target=add)
    process.start()
    process.join()
    print("parent:", numbers)
```

Output:

```text
child : [1]
parent: []
```

| Need | Tool |
|---|---|
| Return results | `ProcessPoolExecutor` (simplest) |
| Stream messages | `multiprocessing.Queue` |
| Two-way channel | `Pipe` |
| One shared number | `Value` (with its lock) |
| Large arrays | `shared_memory` |

Best practice: pass inputs in, return results, share nothing.

---

# ⚡ 14. Why `asyncio`?

**`asyncio` runs many I/O-bound tasks in a single thread by switching whenever a task waits.**
Switching happens only at `await`, so it is *cooperative*: no task is interrupted in the middle of ordinary code.
It scales to thousands of simultaneous connections, because a waiting coroutine costs very little.

```text
Task A: send request ─ await ······················ handle response
Task B:              send request ─ await ······ handle response
Task C:                           send request ─ await ······ handle
        └──────────────────── one thread ────────────────────┘
```

---

# 🎬 15. `async` and `await`

**`async def` defines a coroutine function, and `await` pauses it until another awaitable has finished.**
While it is paused, the event loop can run other tasks.

```python
import asyncio


async def greet(name):
    await asyncio.sleep(0.1)       # non-blocking wait
    return f"Hello, {name}"


async def main():
    message = await greet("Alice")
    print(message)


# Creates the event loop, runs main(), and closes the loop.
asyncio.run(main())
```

Output:

```text
Hello, Alice
```

### Rules

```text
await may only be used inside async def.
asyncio.run() is called once, at the entry point of the program.
Only awaitables can be awaited: coroutines, tasks, futures.
```

---

# 🧩 16. Coroutines

**Calling a coroutine function does not run it; it returns a coroutine object that must be awaited or scheduled.**
This is the same idea as calling a generator function in chapter 10.

```python
import asyncio


async def work():
    print("running")
    return 42


async def main():
    coroutine = work()
    print(type(coroutine).__name__)
    print(await coroutine)


asyncio.run(main())
```

Output:

```text
coroutine
running
42
```

### ⚠️ Common Mistake

Writing `work()` without `await` does nothing except produce the warning `coroutine 'work' was never awaited`.

---

# 🔄 17. The Event Loop

**The event loop repeatedly picks a task that is ready, runs it until its next `await`, and then picks another.**

```text
       Take a ready task
               ↓
Run it until it awaits something
               ↓
Register what it is waiting for
               ↓
Check which waits have finished
               ↓
   Mark those tasks as ready
               ↓
             Repeat
```

Because everything runs in one thread, one task that never awaits stops **all** others.

```python
import asyncio


async def worker(name):
    for step in (1, 2):
        print(name, step)
        await asyncio.sleep(0)     # give others a chance to run


async def main():
    await asyncio.gather(worker("A"), worker("B"))


asyncio.run(main())
```

Output:

```text
A 1
B 1
A 2
B 2
```

---

# 🗂️ 18. Tasks

**A task schedules a coroutine to run concurrently as soon as the event loop gets control.**
Awaiting coroutines one after another is still sequential; creating tasks is what makes them concurrent.

```python
import asyncio
import time


async def fetch(name):
    await asyncio.sleep(0.2)
    return name


async def sequential():
    return [await fetch("a"), await fetch("b")]


async def concurrent():
    first = asyncio.create_task(fetch("a"))
    second = asyncio.create_task(fetch("b"))
    return [await first, await second]


for function in (sequential, concurrent):
    start = time.perf_counter()
    result = asyncio.run(function())
    elapsed = time.perf_counter() - start
    print(function.__name__, result, "under 0.35s:", elapsed < 0.35)
```

Output:

```text
sequential ['a', 'b'] under 0.35s: False
concurrent ['a', 'b'] under 0.35s: True
```

⚠️ Keep a reference to every task. The event loop holds only a weak reference, so a forgotten task may disappear before it finishes.

---

# 🧺 19. `gather()` and `TaskGroup`

**`gather()` runs several awaitables and returns their results in input order.**

```python
import asyncio


async def load(number):
    await asyncio.sleep(0.01 * (3 - number))

    if number == 2:
        raise ValueError("bad item")

    return number


async def main():
    # return_exceptions=True puts errors into the result list.
    results = await asyncio.gather(load(0), load(1), load(2), return_exceptions=True)
    print(results)


asyncio.run(main())
```

Output:

```text
[0, 1, ValueError('bad item')]
```

**`TaskGroup` (Python 3.11+) is the safer modern choice: when one task fails, the others are cancelled and no task is left running.**
Errors arrive as an exception group, so they are handled with `except*`.

```python
import asyncio


async def job(name, delay, fail=False):
    try:
        await asyncio.sleep(delay)
    except asyncio.CancelledError:
        print(name, "cancelled")
        raise

    if fail:
        raise RuntimeError(f"{name} failed")

    return name


async def main():
    async with asyncio.TaskGroup() as group:
        first = group.create_task(job("one", 0.01))
        second = group.create_task(job("two", 0.02))

    # After the block every task has finished.
    print(first.result(), second.result())

    try:
        async with asyncio.TaskGroup() as group:
            group.create_task(job("slow", 1))
            group.create_task(job("broken", 0.01, fail=True))
    except* RuntimeError as errors:
        print([str(error) for error in errors.exceptions])


asyncio.run(main())
```

Output:

```text
one two
slow cancelled
['broken failed']
```

---

# ⏱️ 20. Timeouts & Cancellation

**Every network operation needs a timeout, because a waiting task never fails by itself.**
`asyncio.timeout()` (Python 3.11+) cancels the block when the time is over. Cancellation raises `CancelledError` at the current `await`.

```python
import asyncio


async def slow_query():
    try:
        await asyncio.sleep(10)
    finally:
        print("cleanup runs")      # finally also runs on cancellation


async def main():
    try:
        async with asyncio.timeout(0.05):
            await slow_query()
    except TimeoutError:
        print("too slow")


asyncio.run(main())
```

Output:

```text
cleanup runs
too slow
```

### Rule

If you catch `CancelledError`, clean up and **re-raise** it. Since Python 3.8 it inherits from `BaseException`, so `except Exception` does not catch it by accident.

---

# 🚦 21. Limiting Concurrency with a Semaphore

**A semaphore limits how many tasks may enter a section at the same time.**
Without a limit, 10,000 tasks would open 10,000 connections and probably overload the server or be blocked by it.

```python
import asyncio

active = 0
highest = 0


async def request(semaphore, number):
    global active, highest

    async with semaphore:
        active += 1
        highest = max(highest, active)
        await asyncio.sleep(0.01)
        active -= 1

    return number


async def main():
    semaphore = asyncio.Semaphore(3)
    results = await asyncio.gather(*(request(semaphore, n) for n in range(10)))
    print(len(results), "requests, at most", highest, "at the same time")


asyncio.run(main())
```

Output:

```text
10 requests, at most 3 at the same time
```

No lock is needed for `active += 1`, because there is no `await` between reading and writing it.

---

# 🧱 22. Blocking Code Inside `async`

**A blocking call such as `time.sleep()` or `requests.get()` freezes the whole event loop, not only its own task.**
Use an async library, or move the blocking call to a thread with `asyncio.to_thread()`.

```python
import asyncio
import time


def blocking_read():
    time.sleep(0.2)                  # e.g. an old library without async support
    return "data"


async def heartbeat():
    ticks = 0
    try:
        while True:
            await asyncio.sleep(0.02)
            ticks += 1
    except asyncio.CancelledError:
        return ticks


async def measure(call):
    task = asyncio.create_task(heartbeat())
    await asyncio.sleep(0)
    await call()
    task.cancel()
    return await task


async def bad():
    blocking_read()                  # the heartbeat stops


async def good():
    await asyncio.to_thread(blocking_read)


async def main():
    print("blocked :", await measure(bad), "ticks")
    print("threaded:", await measure(good) > 2)


asyncio.run(main())
```

Output:

```text
blocked : 0 ticks
threaded: True
```

| Blocking | Async alternative |
|---|---|
| `time.sleep()` | `asyncio.sleep()` |
| `requests` | `httpx.AsyncClient`, `aiohttp` |
| `psycopg2` | `asyncpg`, async `psycopg` |
| `subprocess.run()` | `asyncio.create_subprocess_exec()` |
| Heavy calculation | `ProcessPoolExecutor` with `loop.run_in_executor()` |

---

# 📨 23. `asyncio.Queue`

**`asyncio.Queue` connects producers and consumers inside one event loop and limits memory through its maximum size.**

```python
import asyncio


async def producer(queue):
    for number in range(4):
        await queue.put(number)       # waits while the queue is full


async def consumer(queue, results):
    while True:
        number = await queue.get()
        try:
            results.append(number * 10)
        finally:
            queue.task_done()


async def main():
    queue = asyncio.Queue(maxsize=2)
    results = []
    consumers = [asyncio.create_task(consumer(queue, results)) for _ in range(2)]

    await producer(queue)
    await queue.join()                # wait until every item is processed

    for task in consumers:
        task.cancel()

    print(sorted(results))


asyncio.run(main())
```

Output:

```text
[0, 10, 20, 30]
```

---

# 🔁 24. Async Iteration

**`async for` loops over values that arrive with a delay, such as database rows or streamed responses.**

```python
import asyncio


async def pages(count):
    for number in range(1, count + 1):
        await asyncio.sleep(0)        # e.g. request the next page
        yield f"page {number}"


async def main():
    async for page in pages(2):
        print(page)

    print([page async for page in pages(2)])


asyncio.run(main())
```

Output:

```text
page 1
page 2
['page 1', 'page 2']
```

⚠️ `async for` is **not** parallel: it still handles one item after another.

---

# 🧭 25. Choosing the Right Model

```text
Is the program too slow or must it wait for many things?
        │
        No → keep it simple and sequential
        │
       Yes
        ↓
What does it spend its time on?
        │
   ┌────┴─────────┐
Waiting         Calculating
   │                │
   ↓                ↓
Many connections?   NumPy / pandas possible?
   │                │
┌──┴──┐          ┌──┴──┐
Yes   No         Yes   No
 │     │          │     │
 ↓     ↓          ↓     ↓
asyncio threads  vectorize  processes
```

| Situation | Choice |
|---|---|
| Thousands of network connections | `asyncio` |
| A few dozen blocking calls | `ThreadPoolExecutor` |
| Library without async support | Threads |
| Heavy pure-Python calculation | `ProcessPoolExecutor` |
| Numerical arrays | NumPy first |
| FastAPI backend | `asyncio` (plus threads for blocking code) |

---

# 🧪 26. Complete Practical Example

An asynchronous health checker with a concurrency limit, timeout, retries, and a clean report. The network is simulated, so it runs offline.

```python
import asyncio
from dataclasses import dataclass


@dataclass(frozen=True)
class Result:
    url: str
    ok: bool
    detail: str


# Simulated services: (delay in seconds, number of failures first).
SERVICES = {
    "https://api.example.com": [0.01, 0],
    "https://flaky.example.com": [0.01, 1],
    "https://slow.example.com": [5.00, 0],
    "https://down.example.com": [0.01, 99],
}


# Stand-in for an HTTP client call.
async def fake_get(url):
    delay, failures = SERVICES[url]
    await asyncio.sleep(delay)

    if failures > 0:
        SERVICES[url][1] -= 1
        raise ConnectionError("connection refused")

    return 200


# Check one service with a timeout and limited retries.
async def check(url, semaphore, attempts=3, timeout=0.1):
    for attempt in range(1, attempts + 1):
        try:
            async with semaphore, asyncio.timeout(timeout):
                status = await fake_get(url)
                return Result(url, True, f"status {status}, attempt {attempt}")

        except TimeoutError:
            detail = "timeout"
        except ConnectionError as error:
            detail = str(error)

        # Exponential backoff: wait longer after every failure. The
        # semaphore is already released, so other tasks can continue.
        await asyncio.sleep(0.01 * 2 ** attempt)

    return Result(url, False, detail)


async def main():
    semaphore = asyncio.Semaphore(2)

    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(check(url, semaphore)) for url in SERVICES]

    for task in tasks:
        result = task.result()
        mark = "OK  " if result.ok else "FAIL"
        print(f"{mark} {result.url} ({result.detail})")


if __name__ == "__main__":
    asyncio.run(main())
```

Output:

```text
OK   https://api.example.com (status 200, attempt 1)
OK   https://flaky.example.com (status 200, attempt 2)
FAIL https://slow.example.com (timeout)
FAIL https://down.example.com (connection refused)
```

---

# ⚠️ 27. Common Mistakes

```text
❌ Using threads for pure-Python calculations
❌ Sharing mutable data between threads without a lock
❌ Believing that the GIL makes counter += 1 safe
❌ Missing if __name__ == "__main__" with processes
❌ Passing a lambda to ProcessPoolExecutor
❌ Forgetting await
❌ Calling time.sleep() or requests.get() inside async def
❌ await in a loop when the tasks could run together
❌ Starting thousands of tasks without a semaphore
❌ Network calls without a timeout
❌ Never calling future.result(), so errors stay hidden
❌ Calling asyncio.run() inside running async code
```

---

# 🌍 28. Real-Life Project Applications

```text
Web backend
→ Many clients served by one event loop

Web scraping
→ Threads or asyncio with a limit

Data engineering
→ Parallel downloads, one process per file

AI / ML
→ Data loader workers, batch calls to a model API

Automation
→ Copy or check many machines at the same time

Desktop apps
→ Background thread keeps the window responsive

Chat and live updates
→ WebSockets with asyncio
```

---

# 🎤 29. Interview Perspective

### Concurrency vs parallelism?

Concurrency is managing several tasks in overlapping time; parallelism is executing them at the same instant on several cores.

### What is the GIL, and when does it matter?

A CPython lock that lets one thread execute bytecode at a time. It limits CPU-bound threads, but not I/O-bound ones.

### Threads, processes, or `asyncio`?

`asyncio` for very many I/O operations, threads for moderate I/O with blocking libraries, processes for CPU-bound Python code.

### What is a race condition, and how do you prevent it?

A result that depends on timing. Prevent it with locks, queues, immutable data, or by not sharing state.

### What is a deadlock?

Threads waiting for each other forever. Acquire locks in a fixed order and use timeouts.

### What does `await` do?

It pauses the current coroutine until the awaited operation finishes and gives control to the event loop.

### `gather()` vs `TaskGroup`?

Both run tasks concurrently. `TaskGroup` cancels the remaining tasks when one fails and never leaves tasks behind.

### What happens if you call a blocking function in a coroutine?

The whole event loop stops until it returns.

---

# 🧪 30. Final Self-Test — 35 Questions

> **Rule:** Close the notes and answer from memory.

```text
1. What is the difference between concurrency and parallelism?

2. What is an I/O-bound task? Give three examples.

3. What is a CPU-bound task? Give three examples.

4. Compare a process, a thread, and a coroutine.

5. What is the GIL?

6. Why do threads help with I/O despite the GIL?

7. Does the GIL make your code thread-safe?

8. What do start() and join() do?

9. What is a daemon thread?

10. What is a race condition?

11. Why is counter += 1 not atomic?

12. What does a lock guarantee?

13. Why use with lock instead of acquire() and release()?

14. What is a deadlock, and how is it prevented?

15. What is the difference between Lock and RLock?

16. Why is queue.Queue useful?

17. What is a sentinel in a worker queue?

18. What does ThreadPoolExecutor.map() guarantee about order?

19. What is a future?

20. Where does an exception of a submitted task appear?

21. Why do processes need the __main__ guard?

22. Why must arguments be picklable?

23. When is multiprocessing slower than normal code?

24. What does calling a coroutine function return?

25. What does asyncio.run() do?

26. What does the event loop do?

27. Why is awaiting two coroutines in a row not concurrent?

28. What does create_task() do?

29. Compare gather() and TaskGroup.

30. How do you set a timeout in asyncio?

31. What is cancellation, and how should it be handled?

32. Why limit concurrency with a semaphore?

33. What is wrong with time.sleep() in async code?

34. What does asyncio.to_thread() do?

35. How do you choose between the three models?
```

---

# 🏋️ 31. Practice Problems

```text
1. Write parallel_map(function, items, workers) with threads that
   keeps the order and returns errors instead of raising.
2. Write a thread-safe Counter class.
3. Write first_result(*coroutines) that returns the fastest result
   and cancels the rest.
4. Write an async retry function with a timeout per attempt.
```

### Solutions

```python
import asyncio
import threading
from concurrent.futures import ThreadPoolExecutor


# 1. Ordered results, errors as values.
def parallel_map(function, items, workers=4):
    def safe(item):
        try:
            return function(item)
        except Exception as error:
            return error

    with ThreadPoolExecutor(max_workers=workers) as pool:
        return list(pool.map(safe, items))


print(parallel_map(int, ["1", "x", "3"])[::2])
print(type(parallel_map(int, ["x"])[0]).__name__)


# 2. Every access uses the same lock.
class Counter:
    def __init__(self):
        self._value = 0
        self._lock = threading.Lock()

    def increment(self):
        with self._lock:
            self._value += 1

    @property
    def value(self):
        with self._lock:
            return self._value


counter = Counter()
threads = [
    threading.Thread(target=lambda: [counter.increment() for _ in range(1000)])
    for _ in range(4)
]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()
print(counter.value)


# 3. The fastest task wins.
async def first_result(*coroutines):
    tasks = [asyncio.create_task(coroutine) for coroutine in coroutines]
    done, pending = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)

    for task in pending:
        task.cancel()
    await asyncio.gather(*pending, return_exceptions=True)

    return done.pop().result()


async def answer(value, delay):
    await asyncio.sleep(delay)
    return value


print(asyncio.run(first_result(answer("slow", 1), answer("fast", 0.01))))


# 4. A factory creates a new coroutine for each attempt.
async def retry(factory, attempts=3, timeout=0.05):
    for attempt in range(1, attempts + 1):
        try:
            async with asyncio.timeout(timeout):
                return await factory()
        except (TimeoutError, ConnectionError):
            if attempt == attempts:
                raise


delays = iter([1, 1, 0])
print(asyncio.run(retry(lambda: answer("third try", next(delays)))))
```

Output:

```text
[1, 3]
ValueError
4000
fast
third try
```

---

# ⚡ 32. Quick Revision

```text
CONCURRENCY
→ Many tasks in overlapping time

PARALLELISM
→ Many tasks at the same instant

I/O-BOUND
→ Waiting → threads or asyncio

CPU-BOUND
→ Calculating → processes

GIL
→ One thread runs bytecode at a time

RACE CONDITION
→ Result depends on timing

LOCK
→ One thread at a time

DEADLOCK
→ Waiting for each other forever

EXECUTOR
→ Managed pool with futures

COROUTINE
→ Function that can pause

AWAIT
→ Pause and let others run

TASK
→ Coroutine scheduled to run concurrently

TASKGROUP
→ Safe group of tasks

SEMAPHORE
→ Limit simultaneous work

TO_THREAD
→ Keep blocking code out of the loop
```

---

# 🧠 33. Final Mental Model

```text
                     Work
                      │
        ┌─────────────┴─────────────┐
     Waiting                    Calculating
        │                           │
   ┌────┴─────┐                     │
   ↓          ↓                     ↓
asyncio    Threads              Processes
   │          │                     │
1 thread   shared memory        separate memory
await      needs locks          needs pickling
thousands  dozens–hundreds      about number of cores
```

---

# ✅ 34. Chapter Completion Checklist

```text
FOUNDATION
☐ Concurrency vs parallelism
☐ I/O-bound vs CPU-bound
☐ Process, thread, coroutine
☐ GIL

THREADS
☐ Thread, start, join
☐ Race condition
☐ Lock
☐ Deadlock
☐ Queue
☐ ThreadPoolExecutor
☐ Futures

PROCESSES
☐ __main__ guard
☐ Pickling
☐ ProcessPoolExecutor
☐ Data sharing

ASYNCIO
☐ async / await
☐ Event loop
☐ Tasks
☐ gather() and TaskGroup
☐ Timeout and cancellation
☐ Semaphore
☐ to_thread()
☐ async for

ENGINEERING
☐ Choosing the model
☐ Limits and timeouts
☐ Error handling

REVISION
☐ I solved the practice problems.
☐ I can answer the 35 self-test questions.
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
15. Database & API Programming
```

> **Detailed learning:** `14_Concurrency_Async.md`
>
> **Next revision:** `14_Revision_Concurrency_Async.md`
>
> **Next chapter:** `15_Database_API.md`

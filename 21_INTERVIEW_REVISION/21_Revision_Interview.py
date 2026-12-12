"""
Python Engineering - 21. Revision: Python Interview

Purpose
    Revise the most important interview questions actively: think first,
    then look at the answer. Read "21_Interview_Revision.md" before.

How to use
    python 21_Revision_Interview.py                 all output puzzles
    python 21_Revision_Interview.py --mode concepts all concept questions
    python 21_Revision_Interview.py --topic oop     only one topic
    python 21_Revision_Interview.py --count 5       5 random questions
    python 21_Revision_Interview.py --list          show everything without waiting
    python 21_Revision_Interview.py --check         test that all answers are correct
"""

import argparse
import contextlib
import io
import random
import sys
from dataclasses import dataclass
from textwrap import dedent, indent

# ============================================================
# 1. Data structures
# ============================================================


@dataclass(frozen=True)
class Puzzle:
    """A short program whose output must be predicted."""

    topic: str
    code: str
    output: str
    reason: str


@dataclass(frozen=True)
class Concept:
    """A question that must be answered aloud."""

    topic: str
    question: str
    answer: str


# ============================================================
# 2. Output puzzles
# ============================================================

PUZZLES = [
    # --- Core Python -----------------------------------------
    Puzzle(
        "core",
        """
        a = [1, 2]
        b = a
        a += [3]
        a = a + [4]
        print(a, b)
        """,
        "[1, 2, 3, 4] [1, 2, 3]",
        "+= changes the shared list, but a + [4] creates a new list.",
    ),
    Puzzle(
        "core",
        """
        print(0 or "x", "a" and "", [] or None)
        """,
        "x  None",
        "and / or return one of their operands, not necessarily a boolean.",
    ),
    Puzzle(
        "core",
        """
        print(-7 // 2, -7 % 2, 2 ** 3 ** 2)
        """,
        "-4 1 512",
        "// rounds down, % has the sign of the divisor, ** starts on the right.",
    ),
    Puzzle(
        "core",
        """
        print(False == False in [False])
        """,
        "True",
        "A chained comparison: (False == False) and (False in [False]).",
    ),
    Puzzle(
        "core",
        """
        for n in [2, 4]:
            if n % 2:
                break
        else:
            print("no break")
        """,
        "no break",
        "The else of a loop runs when the loop ended without break.",
    ),
    # --- Collections -----------------------------------------
    Puzzle(
        "collections",
        """
        print({1: "int", 1.0: "float", True: "bool"})
        """,
        "{1: 'bool'}",
        "The three keys are equal and have equal hashes: first key, last value.",
    ),
    Puzzle(
        "collections",
        """
        grid = [[0] * 2] * 2
        grid[0][0] = 5
        print(grid)
        """,
        "[[5, 0], [5, 0]]",
        "Both rows are the same list object.",
    ),
    Puzzle(
        "collections",
        """
        numbers = [3, 1, 2]
        print(numbers.sort(), numbers)
        """,
        "None [1, 2, 3]",
        "list.sort() changes the list in place and returns None.",
    ),
    Puzzle(
        "collections",
        """
        items = [1, 2, 2, 3]
        for item in items:
            if item == 2:
                items.remove(item)
        print(items)
        """,
        "[1, 2, 3]",
        "Removing while iterating skips the next item.",
    ),
    Puzzle(
        "collections",
        """
        print(type((1)).__name__, type((1,)).__name__, type({}).__name__)
        """,
        "int tuple dict",
        "The comma makes a tuple, and {} is an empty dictionary, not a set.",
    ),
    # --- Functions -------------------------------------------
    Puzzle(
        "functions",
        """
        def add(x, items=[]):
            items.append(x)
            return items

        add(1)
        print(add(2), add(3, []))
        """,
        "[1, 2] [3]",
        "The default list is created once and shared by all calls that use it.",
    ),
    Puzzle(
        "functions",
        """
        functions = [lambda: i for i in range(3)]
        print([f() for f in functions])
        """,
        "[2, 2, 2]",
        "Late binding: i is looked up when the lambda is called.",
    ),
    Puzzle(
        "functions",
        """
        def change(items):
            items.append(3)
            items = [0]

        data = [1]
        change(data)
        print(data)
        """,
        "[1, 3]",
        "Mutation is visible to the caller; rebinding the parameter is not.",
    ),
    Puzzle(
        "functions",
        """
        x = 1

        def show():
            try:
                print(x)
            except UnboundLocalError:
                print("UnboundLocalError")
            x = 2

        show()
        """,
        "UnboundLocalError",
        "An assignment anywhere in the function makes x local everywhere in it.",
    ),
    # --- OOP -------------------------------------------------
    Puzzle(
        "oop",
        """
        class Counter:
            total = 0

            def add(self):
                self.total += 1

        a, b = Counter(), Counter()
        a.add()
        print(a.total, b.total, Counter.total)
        """,
        "1 0 0",
        "+= reads the class attribute but writes an instance attribute.",
    ),
    Puzzle(
        "oop",
        """
        class A:
            def run(self):
                return "A"

        class B(A):
            def run(self):
                return "B" + super().run()

        class C(A):
            def run(self):
                return "C" + super().run()

        class D(B, C):
            pass

        print(D().run())
        """,
        "BCA",
        "The MRO is D, B, C, A: super() in B continues with C.",
    ),
    Puzzle(
        "oop",
        """
        class Point:
            def __eq__(self, other):
                return True

        try:
            hash(Point())
        except TypeError:
            print("unhashable")
        """,
        "unhashable",
        "Defining __eq__ without __hash__ sets __hash__ to None.",
    ),
    # --- Exceptions ------------------------------------------
    Puzzle(
        "exceptions",
        """
        def f():
            try:
                return "try"
            finally:
                print("finally", end=" ")

        print(f())
        """,
        "finally try",
        "finally runs before the function really returns.",
    ),
    Puzzle(
        "exceptions",
        """
        try:
            print("a", end=" ")
        except ValueError:
            print("b", end=" ")
        else:
            print("c", end=" ")
        finally:
            print("d")
        """,
        "a c d",
        "else runs only without an exception, finally always.",
    ),
    # --- Iterators, generators, decorators -------------------
    Puzzle(
        "generators",
        """
        numbers = (n for n in range(3))
        print(sum(numbers), sum(numbers))
        """,
        "3 0",
        "A generator can be consumed only once.",
    ),
    Puzzle(
        "generators",
        """
        def steps():
            print("start", end=" ")
            yield 1

        generator = steps()
        print("created", end=" ")
        print(next(generator))
        """,
        "created start 1",
        "The body of a generator runs only when a value is requested.",
    ),
    Puzzle(
        "decorators",
        """
        def star(f):
            return lambda: "*" + f() + "*"

        def dash(f):
            return lambda: "-" + f() + "-"

        @star
        @dash
        def word():
            return "hi"

        print(word())
        """,
        "*-hi-*",
        "Decorators are applied from bottom to top: star(dash(word)).",
    ),
    # --- Memory ----------------------------------------------
    Puzzle(
        "memory",
        """
        import copy

        data = [[1], [2]]
        shallow, deep = copy.copy(data), copy.deepcopy(data)
        data[0].append(9)
        print(shallow[0], deep[0])
        """,
        "[1, 9] [1]",
        "A shallow copy shares the inner objects, a deep copy does not.",
    ),
    # --- Concurrency -----------------------------------------
    Puzzle(
        "concurrency",
        """
        import asyncio

        async def work(name, seconds):
            await asyncio.sleep(seconds)
            print(name, end=" ")
            return name

        async def main():
            print(await asyncio.gather(work("a", 0.05), work("b", 0.01)))

        asyncio.run(main())
        """,
        "b a ['a', 'b']",
        "Tasks finish in their own order; gather keeps the order of the arguments.",
    ),
]

# ============================================================
# 3. Concept questions
# ============================================================

CONCEPTS = [
    Concept("core", "What is the difference between is and ==?",
            "is compares identity, == compares values. Use is for None."),
    Concept("core", "Is Python compiled or interpreted?",
            "Both: source code becomes bytecode, and a virtual machine runs it."),
    Concept("collections", "List, tuple, set, or dictionary?",
            "Changeable sequence, fixed record, unique values, key-value pairs."),
    Concept("collections", "Why is a lookup in a dictionary fast?",
            "The hash of the key gives the position: O(1) on average."),
    Concept("functions", "What is LEGB?",
            "Name lookup order: Local, Enclosing, Global, Built-in."),
    Concept("functions", "What is a closure?",
            "A function that remembers variables of its enclosing scope."),
    Concept("oop", "What are the four pillars of OOP?",
            "Encapsulation, abstraction, inheritance, polymorphism."),
    Concept("oop", "Composition or inheritance?",
            "Inheritance for 'is a', composition for 'has a'. Prefer composition "
            "for reuse because it couples less."),
    Concept("exceptions", "Why is a bare except dangerous?",
            "It catches KeyboardInterrupt and SystemExit and hides real bugs."),
    Concept("generators", "Iterable or iterator?",
            "An iterable creates iterators; an iterator produces values once."),
    Concept("decorators", "What does functools.wraps do?",
            "It keeps the name, docstring, and metadata of the original function."),
    Concept("memory", "How does CPython free memory?",
            "Reference counting, plus a garbage collector for cycles."),
    Concept("concurrency", "What is the GIL?",
            "A lock that lets only one thread execute Python bytecode at a time."),
    Concept("concurrency", "Threads, processes, or asyncio?",
            "Blocking I/O, CPU-bound work, or very many network operations."),
    Concept("engineering", "How do you prevent SQL injection?",
            "With parameterized queries, never with string formatting."),
    Concept("engineering", "Which requests may be retried?",
            "Temporary failures of idempotent operations, with backoff and a limit."),
    Concept("engineering", "How do you make a program faster?",
            "Measure first, then improve the algorithm or data structure."),
    Concept("engineering", "Fixture or mock?",
            "A fixture prepares a test; a mock replaces and records a dependency."),
]

# ============================================================
# 4. Logic
# ============================================================


def run_code(code: str) -> str:
    """Execute a puzzle and return what it printed."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        # exec() is acceptable here only because this file contains the code.
        # Never use it for input from users.
        exec(compile(dedent(code), "<puzzle>", "exec"), {"__name__": "puzzle"})
    return buffer.getvalue().strip()


def check() -> int:
    """Compare every expected output with the real output."""
    failures = 0
    for number, puzzle in enumerate(PUZZLES, start=1):
        real = run_code(puzzle.code)
        if real != puzzle.output:
            failures += 1
            print(f"puzzle {number}: expected {puzzle.output!r}, got {real!r}")

    print(f"{len(PUZZLES) - failures}/{len(PUZZLES)} puzzles are correct")
    return 1 if failures else 0


def select(items: list, topic: str | None, count: int | None) -> list:
    """Filter by topic and choose random items."""
    chosen = [item for item in items if topic in (None, item.topic)]
    if count is not None and count < len(chosen):
        chosen = random.sample(chosen, count)
    return chosen


def ask_puzzles(puzzles: list[Puzzle], wait: bool) -> None:
    correct = 0
    for number, puzzle in enumerate(puzzles, start=1):
        print(f"\n--- Puzzle {number}/{len(puzzles)} [{puzzle.topic}] ---\n")
        print(indent(dedent(puzzle.code).strip(), "    "))

        if wait:
            # Spaces are ignored, so that typing is not the difficult part.
            answer = "".join(input("\nYour prediction: ").split())
            is_correct = answer == "".join(puzzle.output.split())
            correct += is_correct
            print("Correct!" if is_correct else "Not quite.")

        print(f"\nOutput: {puzzle.output}")
        print(f"Why:    {puzzle.reason}")

    if wait and puzzles:
        print(f"\nResult: {correct}/{len(puzzles)}")


def ask_concepts(concepts: list[Concept], wait: bool) -> None:
    for number, concept in enumerate(concepts, start=1):
        print(f"\n--- Question {number}/{len(concepts)} [{concept.topic}] ---")
        print(concept.question)
        if wait:
            input("Answer aloud, then press Enter... ")
        print(f"Answer: {concept.answer}")


# ============================================================
# 5. Command line
# ============================================================


def main(argv: list[str] | None = None) -> int:
    topics = sorted({item.topic for item in [*PUZZLES, *CONCEPTS]})

    parser = argparse.ArgumentParser(description="Python interview revision")
    parser.add_argument("--mode", choices=["puzzles", "concepts"], default="puzzles")
    parser.add_argument("--topic", choices=topics)
    parser.add_argument("--count", type=int, help="number of random questions")
    parser.add_argument("--list", action="store_true", help="show answers without waiting")
    parser.add_argument("--check", action="store_true", help="verify all puzzle answers")
    args = parser.parse_args(argv)

    if args.count is not None and args.count < 1:
        parser.error("--count must be at least 1")
    if args.check:
        return check()

    source = PUZZLES if args.mode == "puzzles" else CONCEPTS
    questions = select(source, args.topic, args.count)
    if not questions:
        print("No questions for this selection. Try the other --mode.")
        return 0

    ask = ask_puzzles if args.mode == "puzzles" else ask_concepts
    try:
        ask(questions, wait=not args.list)
    except (KeyboardInterrupt, EOFError):
        print("\nStopped. See you next time!")
    return 0


if __name__ == "__main__":
    sys.exit(main())

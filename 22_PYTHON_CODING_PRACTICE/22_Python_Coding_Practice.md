# 🐍 Python Engineering — 22. Python Coding Practice

> **Purpose:** Turn Python knowledge into problem-solving skill by learning the small number of patterns behind most coding problems.
>
> This chapter moves from beginner problems to strings, arrays, hashing, sets, two pointers, stacks, queues, recursion, searching, sorting, linked lists, trees, graphs, and dynamic programming.
>
> **Important:** Reading a solution is not practice. Try every problem for at least 15 minutes before you look, and write the solution again from memory the next day.

---

# 🗺️ Chapter Roadmap

```text
22. Python Coding Practice
│
├── 01. Method
│   ├── How to Practise
│   ├── Complexity
│   └── Choosing a Pattern
│
├── 02. Basic Problems
│   ├── Beginner Python
│   ├── Strings
│   └── Lists & Arrays
│
├── 03. Fast Lookup
│   ├── Hashing & Dictionary
│   └── Set-Based Problems
│
├── 04. Linear Patterns
│   ├── Two Pointers
│   ├── Sliding Window
│   └── Stack & Queue
│
├── 05. Recursion & Order
│   ├── Recursion
│   ├── Backtracking
│   ├── Searching
│   ├── Sorting Algorithms
│   └── Heaps
│
├── 06. Data Structures
│   ├── Linked Lists
│   ├── Trees
│   └── Graphs
│
├── 07. Dynamic Programming
│   ├── Memoization
│   └── Tabulation
│
└── 08. Final Practice
    ├── Practical Example
    ├── Extra Problems
    └── Practice Plan
```

---

# 🧭 01. How to Practise

**Coding skill grows from solving, reviewing, and repeating, not from the number of problems you have seen.**

```text
     Read the problem and restate it
                    ↓
Write two examples, including an edge case
                    ↓
       Find a simple solution first
                    ↓
           State its complexity
                    ↓
   Look for repeated work and remove it
                    ↓
              Write the code
                    ↓
Test: normal, empty, one item, duplicates
                    ↓
       Compare with other solutions
                    ↓
    Repeat it after 1, 7, and 30 days
```

### If you are stuck

```text
Solve a tiny example by hand and watch what you do
Solve an easier version of the problem
Ask: what information would make this step immediate?
Sort the input. Does it become easier?
After 30 minutes: read only the first hint, not the code
```

---

# ⏱️ 02. Complexity

**Big O notation describes how the number of steps or the memory grows when the input grows.**

| Complexity | Name | Example | Steps for n = 1,000 |
|---|---|---|---|
| O(1) | Constant | Dictionary lookup | 1 |
| O(log n) | Logarithmic | Binary search | about 10 |
| O(n) | Linear | One loop | 1,000 |
| O(n log n) | Linearithmic | Sorting | about 10,000 |
| O(n²) | Quadratic | Two nested loops | 1,000,000 |
| O(2ⁿ) | Exponential | All subsets | Impossible |

### What is fast enough?

```text
n ≤ 20          O(2ⁿ) can work
n ≤ 1,000       O(n²) can work
n ≤ 100,000     O(n log n) or better
n ≤ 10,000,000  O(n)
```

### Hidden costs in Python

```text
x in my_list        → O(n)
my_list.pop(0)      → O(n)
my_list[a:b]        → O(b - a), it copies
text += "x" in loop → up to O(n²)
sorted(items)       → O(n log n)
```

---

# 🧩 03. Choosing a Pattern

| The problem says... | Try |
|---|---|
| "Have I seen this before?", "count", "group" | Dictionary or set |
| Sorted array, pairs, palindrome | Two pointers |
| Longest or shortest continuous part | Sliding window |
| Matching brackets, undo, "next greater" | Stack |
| Level by level, shortest path without weights | Queue (BFS) |
| Sorted data, "find the smallest value that works" | Binary search |
| The k largest or smallest | Heap |
| All combinations or permutations | Backtracking |
| Trees, nested data | Recursion (DFS) |
| "How many ways", "minimum cost", repeated subproblems | Dynamic programming |

---

# 🌱 04. Beginner Python Problems

### 1. FizzBuzz

**Problem:** For 1 to n, replace multiples of 3 with Fizz, of 5 with Buzz, and of both with FizzBuzz.

```python
def fizz_buzz(n):
    result = []
    for number in range(1, n + 1):
        # Build the word step by step: no special case for 15.
        word = "Fizz" * (number % 3 == 0) + "Buzz" * (number % 5 == 0)
        result.append(word or str(number))
    return result


print(fizz_buzz(15))
```

Output:

```text
['1', '2', 'Fizz', '4', 'Buzz', 'Fizz', '7', '8', 'Fizz', 'Buzz', '11', 'Fizz', '13', '14', 'FizzBuzz']
```

### 2. Prime numbers

**Problem:** Check one number, and find all primes up to n.

```python
def is_prime(number):
    if number < 2:
        return False
    # A divisor above the square root has a partner below it.
    divisor = 2
    while divisor * divisor <= number:
        if number % divisor == 0:
            return False
        divisor += 1
    return True


def primes_up_to(n):
    """Sieve of Eratosthenes: cross out the multiples."""
    is_candidate = [False, False] + [True] * (n - 1)
    for number in range(2, int(n ** 0.5) + 1):
        if is_candidate[number]:
            for multiple in range(number * number, n + 1, number):
                is_candidate[multiple] = False
    return [number for number, prime in enumerate(is_candidate) if prime]


print([n for n in range(20) if is_prime(n)])
print(primes_up_to(30))
```

Output:

```text
[2, 3, 5, 7, 11, 13, 17, 19]
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```

**Complexity:** one check O(√n); the sieve O(n log log n).

### 3. Digits

**Problem:** Sum the digits of a number and reverse it without converting to a string.

```python
def digit_sum(number):
    total = 0
    while number:
        number, digit = divmod(number, 10)     # remove the last digit
        total += digit
    return total


def reverse_number(number):
    result = 0
    while number:
        number, digit = divmod(number, 10)
        result = result * 10 + digit
    return result


print(digit_sum(1234), reverse_number(1230))
```

Output:

```text
10 321
```

### 4. Greatest common divisor

```python
def gcd(a, b):
    # Euclid: gcd(a, b) equals gcd(b, a % b).
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    return a // gcd(a, b) * b


print(gcd(48, 18), lcm(4, 6))
```

Output:

```text
6 12
```

### 5. Fibonacci

```python
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


print([fibonacci(i) for i in range(10)])
```

Output:

```text
[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
```

---

# 🔤 05. String Problems

### 1. Palindrome

**Problem:** Ignore case, spaces, and punctuation.

```python
def is_palindrome(text):
    cleaned = [character.lower() for character in text if character.isalnum()]
    return cleaned == cleaned[::-1]


print(is_palindrome("A man, a plan, a canal: Panama"), is_palindrome("Python"))
```

Output:

```text
True False
```

### 2. Anagram

**Problem:** Do two words consist of the same letters?

```python
from collections import Counter


def is_anagram(first, second):
    # Comparing counts is O(n); sorting both would be O(n log n).
    return Counter(first) == Counter(second)


print(is_anagram("listen", "silent"), is_anagram("rat", "car"))
```

Output:

```text
True False
```

### 3. First unique character

```python
from collections import Counter


def first_unique(text):
    counts = Counter(text)                    # first pass: count
    for index, character in enumerate(text):  # second pass: find
        if counts[character] == 1:
            return index
    return -1


print(first_unique("leetcode"), first_unique("aabb"))
```

Output:

```text
0 -1
```

### 4. Run-length encoding

```python
from itertools import groupby


def encode(text):
    return "".join(f"{key}{len(list(group))}" for key, group in groupby(text))


print(encode("aaabbc"))
```

Output:

```text
a3b2c1
```

### 5. Longest common prefix

```python
def common_prefix(words):
    if not words:
        return ""
    # The smallest and the largest word differ the most.
    first, last = min(words), max(words)
    for index, character in enumerate(first):
        if character != last[index]:
            return first[:index]
    return first


print(common_prefix(["flower", "flow", "flight"]), repr(common_prefix(["dog", "car"])))
```

Output:

```text
fl ''
```

---

# 📋 06. List & Array Problems

### 1. Second largest value

```python
def second_largest(numbers):
    largest = second = None
    for number in numbers:
        if largest is None or number > largest:
            largest, second = number, largest
        elif number != largest and (second is None or number > second):
            second = number
    return second


print(second_largest([4, 9, 9, 7]), second_largest([5, 5]))
```

Output:

```text
7 None
```

### 2. Rotate a list

```python
def rotate(items, steps):
    if not items:
        return []
    steps %= len(items)                 # full rounds change nothing
    return items[-steps:] + items[:-steps]


print(rotate([1, 2, 3, 4, 5], 2), rotate([1, 2, 3], 4))
```

Output:

```text
[4, 5, 1, 2, 3] [3, 1, 2]
```

### 3. Maximum subarray (Kadane)

**Problem:** Find the largest sum of a continuous part.

```python
def max_subarray(numbers):
    best = current = numbers[0]
    for number in numbers[1:]:
        # Continue the old part, or start again here?
        current = max(number, current + number)
        best = max(best, current)
    return best


print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]), max_subarray([-3, -1]))
```

Output:

```text
6 -1
```

**Complexity:** O(n) instead of O(n²) for testing all parts.

### 4. Product of all other values

**Problem:** Do it without division.

```python
def product_except_self(numbers):
    result = [1] * len(numbers)

    left = 1                                  # product of everything to the left
    for i in range(len(numbers)):
        result[i] = left
        left *= numbers[i]

    right = 1                                 # product of everything to the right
    for i in reversed(range(len(numbers))):
        result[i] *= right
        right *= numbers[i]

    return result


print(product_except_self([1, 2, 3, 4]))
```

Output:

```text
[24, 12, 8, 6]
```

### 5. Merge overlapping intervals

```python
def merge_intervals(intervals):
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)     # overlap: extend
        else:
            merged.append([start, end])
    return merged


print(merge_intervals([[8, 10], [1, 3], [2, 6]]))
```

Output:

```text
[[1, 6], [8, 10]]
```

### 6. Rotate a matrix by 90 degrees

```python
def rotate_matrix(matrix):
    # Reverse the rows, then exchange rows and columns.
    return [list(row) for row in zip(*matrix[::-1])]


print(rotate_matrix([[1, 2], [3, 4]]))
```

Output:

```text
[[3, 1], [4, 2]]
```

---

# 🗝️ 07. Hashing & Dictionary Problems

**Idea:** remember what you have already seen, so that a search becomes O(1).

### 1. Two sum

```python
def two_sum(numbers, target):
    seen = {}                                  # value → index
    for index, number in enumerate(numbers):
        if target - number in seen:
            return [seen[target - number], index]
        seen[number] = index
    return []


print(two_sum([2, 7, 11, 15], 9), two_sum([1, 2], 7))
```

Output:

```text
[0, 1] []
```

### 2. Group anagrams

```python
from collections import defaultdict


def group_anagrams(words):
    groups = defaultdict(list)
    for word in words:
        groups["".join(sorted(word))].append(word)    # the same key for all anagrams
    return list(groups.values())


print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
```

Output:

```text
[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
```

### 3. Number of subarrays with sum k

**Idea:** the sum between two positions is the difference of two prefix sums.

```python
from collections import defaultdict


def count_subarrays(numbers, k):
    earlier = defaultdict(int)
    earlier[0] = 1                 # the empty prefix
    prefix = result = 0

    for number in numbers:
        prefix += number
        result += earlier[prefix - k]
        earlier[prefix] += 1
    return result


print(count_subarrays([1, 1, 1], 2), count_subarrays([1, -1, 0], 0))
```

Output:

```text
2 3
```

### 4. The k most frequent values

```python
from collections import Counter


def top_k(items, k):
    return [item for item, _ in Counter(items).most_common(k)]


print(top_k([1, 1, 1, 2, 2, 3], 2))
```

Output:

```text
[1, 2]
```

---

# 🔵 08. Set-Based Problems

### 1. Find the missing number

**Problem:** A list contains all numbers from 0 to n except one.

```python
def missing_number(numbers):
    n = len(numbers)
    # The expected sum minus the real sum. No extra memory is necessary.
    return n * (n + 1) // 2 - sum(numbers)


print(missing_number([3, 0, 1]))
print(set(range(4)) - {3, 0, 1})          # the same idea with a set
```

Output:

```text
2
{2}
```

### 2. Longest sequence of consecutive numbers

```python
def longest_consecutive(numbers):
    values = set(numbers)
    best = 0
    for value in values:
        # Count only from the START of a sequence. This keeps it O(n).
        if value - 1 not in values:
            length = 1
            while value + length in values:
                length += 1
            best = max(best, length)
    return best


print(longest_consecutive([100, 4, 200, 1, 3, 2]), longest_consecutive([]))
```

Output:

```text
4 0
```

### 3. Happy number

**Problem:** Repeatedly replace a number by the sum of its squared digits. Does it reach 1?

```python
def is_happy(number):
    seen = set()
    while number != 1 and number not in seen:    # a repeated value is a cycle
        seen.add(number)
        number = sum(int(digit) ** 2 for digit in str(number))
    return number == 1


print(is_happy(19), is_happy(2))
```

Output:

```text
True False
```

### 4. Valid Sudoku unit

```python
def has_no_repeats(cells):
    digits = [cell for cell in cells if cell != "."]
    return len(digits) == len(set(digits))


print(has_no_repeats("53..7...."), has_no_repeats("5.5......"))
```

Output:

```text
True False
```

---

# 👉👈 09. Two-Pointer Problems

**Two pointers move through the data in a controlled way, so that nested loops are unnecessary.**

```text
Opposite ends:   L →            ← R    sorted pairs, palindromes
Same direction:  slow →  fast →        removing, cycles
Two lists:       i → in A,  j → in B   merging
```

### 1. Pair with a given sum in a sorted list

```python
def pair_sum(numbers, target):
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return left, right
        if total < target:
            left += 1            # a larger sum is needed
        else:
            right -= 1           # a smaller sum is needed
    return None


print(pair_sum([1, 3, 4, 6, 9], 10))
```

Output:

```text
(0, 4)
```

### 2. Move zeros to the end, in place

```python
def move_zeros(numbers):
    write = 0
    for read in range(len(numbers)):
        if numbers[read] != 0:
            numbers[write], numbers[read] = numbers[read], numbers[write]
            write += 1
    return numbers


print(move_zeros([0, 1, 0, 3, 12]))
```

Output:

```text
[1, 3, 12, 0, 0]
```

### 3. Container with the most water

```python
def max_area(heights):
    left, right, best = 0, len(heights) - 1, 0
    while left < right:
        best = max(best, (right - left) * min(heights[left], heights[right]))
        # Only a higher border can improve the result: move the lower one.
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    return best


print(max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]))
```

Output:

```text
49
```

### 4. Three numbers with sum zero

```python
def three_sum(numbers):
    numbers = sorted(numbers)
    result = []

    for i, first in enumerate(numbers):
        if i and first == numbers[i - 1]:
            continue                             # skip repeated first values
        left, right = i + 1, len(numbers) - 1
        while left < right:
            total = first + numbers[left] + numbers[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                result.append([first, numbers[left], numbers[right]])
                left += 1
                while left < right and numbers[left] == numbers[left - 1]:
                    left += 1
    return result


print(three_sum([-1, 0, 1, 2, -1, -4]))
```

Output:

```text
[[-1, -1, 2], [-1, 0, 1]]
```

**Complexity:** O(n²) instead of O(n³).

---

# 🪟 10. Sliding Window Problems

**A sliding window is a continuous part that grows at the right side and shrinks at the left side.**

### 1. Largest sum of k neighbours

```python
def max_window_sum(numbers, k):
    window = sum(numbers[:k])
    best = window
    for i in range(k, len(numbers)):
        window += numbers[i] - numbers[i - k]    # one enters, one leaves
        best = max(best, window)
    return best


print(max_window_sum([2, 1, 5, 1, 3, 2], 3))
```

Output:

```text
9
```

### 2. Longest substring without repeated characters

```python
def longest_unique(text):
    last_seen = {}
    start = best = 0
    for end, character in enumerate(text):
        # Jump behind the previous occurrence, if it is inside the window.
        if last_seen.get(character, -1) >= start:
            start = last_seen[character] + 1
        last_seen[character] = end
        best = max(best, end - start + 1)
    return best


print(longest_unique("abcabcbb"), longest_unique("abba"), longest_unique(""))
```

Output:

```text
3 2 0
```

---

# 📚 11. Stack & Queue Problems

**Stack:** last in, first out (`list`). **Queue:** first in, first out (`collections.deque`).

### 1. Valid brackets

```python
def is_balanced(text):
    partner = {")": "(", "]": "[", "}": "{"}
    stack = []
    for character in text:
        if character in partner.values():
            stack.append(character)
        elif character in partner:
            if not stack or stack.pop() != partner[character]:
                return False
    return not stack              # open brackets left over?


print(is_balanced("{[()]}"), is_balanced("(]"), is_balanced("(("))
```

Output:

```text
True False False
```

### 2. Stack that knows its minimum

```python
class MinStack:

    def __init__(self):
        self._items = []          # (value, minimum up to here)

    def push(self, value):
        minimum = min(value, self._items[-1][1]) if self._items else value
        self._items.append((value, minimum))

    def pop(self):
        return self._items.pop()[0]

    def minimum(self):
        return self._items[-1][1]


stack = MinStack()
for value in (5, 2, 7):
    stack.push(value)
print(stack.minimum(), stack.pop(), stack.pop(), stack.minimum())
```

Output:

```text
2 7 2 5
```

### 3. Days until a warmer temperature

**Idea:** a monotonic stack keeps the days that still wait for an answer.

```python
def warmer_days(temperatures):
    result = [0] * len(temperatures)
    waiting = []
    for day, temperature in enumerate(temperatures):
        while waiting and temperatures[waiting[-1]] < temperature:
            earlier = waiting.pop()
            result[earlier] = day - earlier
        waiting.append(day)
    return result


print(warmer_days([73, 74, 75, 71, 69, 72, 76, 73]))
```

Output:

```text
[1, 1, 4, 2, 1, 1, 0, 0]
```

### 4. Queue built from two stacks

```python
class Queue:

    def __init__(self):
        self._inbox, self._outbox = [], []

    def enqueue(self, item):
        self._inbox.append(item)

    def dequeue(self):
        if not self._outbox:
            while self._inbox:                  # moving reverses the order
                self._outbox.append(self._inbox.pop())
        return self._outbox.pop()


queue = Queue()
queue.enqueue("a")
queue.enqueue("b")
print(queue.dequeue(), queue.dequeue())
```

Output:

```text
a b
```

Every item is moved at most once, so both operations take O(1) on average.

---

# 🌀 12. Recursion Problems

**A recursive solution needs a base case, a smaller subproblem, and a way to combine the results.**

### 1. Flatten a nested list

```python
def flatten(items):
    result = []
    for item in items:
        if isinstance(item, list):
            result.extend(flatten(item))     # the smaller problem
        else:
            result.append(item)              # the base case
    return result


print(flatten([1, [2, [3, []]], 4]))
```

Output:

```text
[1, 2, 3, 4]
```

### 2. Fast power

```python
def power(base, exponent):
    if exponent == 0:
        return 1
    half = power(base, exponent // 2)
    return half * half * (base if exponent % 2 else 1)


print(power(2, 10), power(3, 5))
```

Output:

```text
1024 243
```

**Complexity:** O(log n) multiplications instead of O(n).

### 3. Tower of Hanoi

```python
def hanoi(n, source="A", target="C", helper="B"):
    if n == 0:
        return []
    return (
        hanoi(n - 1, source, helper, target)     # move the smaller ones away
        + [f"{source}→{target}"]                 # move the largest one
        + hanoi(n - 1, helper, target, source)   # put the smaller ones on top
    )


print(hanoi(2), len(hanoi(5)))
```

Output:

```text
['A→B', 'A→C', 'B→C'] 31
```

---

# 🧗 13. Backtracking Problems

**Backtracking builds a solution step by step and takes back the last choice when it cannot lead further.**

```text
choose → explore → un-choose
```

### 1. All subsets

```python
def subsets(items):
    result, current = [], []

    def explore(start):
        result.append(current.copy())        # save a copy, not the shared list
        for i in range(start, len(items)):
            current.append(items[i])         # choose
            explore(i + 1)                   # explore
            current.pop()                    # un-choose

    explore(0)
    return result


print(subsets([1, 2, 3]))
```

Output:

```text
[[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]
```

### 2. Permutations

```python
def permutations(items):
    if len(items) <= 1:
        return [items[:]]
    return [
        [items[i], *rest]
        for i in range(len(items))
        for rest in permutations(items[:i] + items[i + 1:])
    ]


print(permutations([1, 2, 3]))
```

Output:

```text
[[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]
```

### 3. N queens

**Problem:** In how many ways can n queens stand on an n × n board without attacking each other?

```python
def count_queens(n, row=0, columns=(), down=(), up=()):
    if row == n:
        return 1
    return sum(
        count_queens(n, row + 1, columns + (c,), down + (row - c,), up + (row + c,))
        for c in range(n)
        # Same column or same diagonal is not allowed.
        if c not in columns and row - c not in down and row + c not in up
    )


print([count_queens(n) for n in range(1, 7)])
```

Output:

```text
[1, 0, 0, 2, 10, 4]
```

---

# 🔎 14. Searching Algorithms

### 1. Binary search

**Condition:** the data is sorted. Each step removes half of the remaining items.

```python
def binary_search(items, target):
    left, right = 0, len(items) - 1
    while left <= right:
        middle = (left + right) // 2
        if items[middle] == target:
            return middle
        if items[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1


print(binary_search([1, 3, 5, 7, 9], 7), binary_search([1, 3], 2), binary_search([], 1))
```

Output:

```text
3 -1 -1
```

### 2. First position that is not smaller

```python
from bisect import bisect_left


def lower_bound(items, target):
    left, right = 0, len(items)
    while left < right:
        middle = (left + right) // 2
        if items[middle] < target:
            left = middle + 1
        else:
            right = middle               # middle may be the answer
    return left


data = [1, 2, 2, 2, 5]
print(lower_bound(data, 2), lower_bound(data, 4), bisect_left(data, 2))
```

Output:

```text
1 4 1
```

In real code use the `bisect` module.

### 3. Search in a rotated sorted list

```python
def search_rotated(items, target):
    left, right = 0, len(items) - 1
    while left <= right:
        middle = (left + right) // 2
        if items[middle] == target:
            return middle
        if items[left] <= items[middle]:             # the left half is sorted
            if items[left] <= target < items[middle]:
                right = middle - 1
            else:
                left = middle + 1
        else:                                        # the right half is sorted
            if items[middle] < target <= items[right]:
                left = middle + 1
            else:
                right = middle - 1
    return -1


print(search_rotated([4, 5, 6, 7, 0, 1, 2], 0), search_rotated([4, 5, 1], 3))
```

Output:

```text
4 -1
```

### 4. Binary search on the answer

**Problem:** Ship packages in the given order within `days` days. What is the smallest ship capacity?

```python
def smallest_capacity(weights, days):

    def days_needed(capacity):
        used, load = 1, 0
        for weight in weights:
            if load + weight > capacity:
                used, load = used + 1, 0
            load += weight
        return used

    # If a capacity works, every larger capacity works too.
    left, right = max(weights), sum(weights)
    while left < right:
        middle = (left + right) // 2
        if days_needed(middle) <= days:
            right = middle
        else:
            left = middle + 1
    return left


print(smallest_capacity([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5))
```

Output:

```text
15
```

---

# 🔃 15. Sorting Algorithms

**In real code use `sorted()`. You learn the algorithms because they teach important ideas.**

| Algorithm | Average | Worst | Memory | Stable |
|---|---|---|---|---|
| Bubble sort | O(n²) | O(n²) | O(1) | Yes |
| Insertion sort | O(n²) | O(n²) | O(1) | Yes |
| Merge sort | O(n log n) | O(n log n) | O(n) | Yes |
| Quicksort | O(n log n) | O(n²) | O(log n) in place | No |
| Counting sort | O(n + k) | O(n + k) | O(n + k) | Yes |
| Python `sorted()` | O(n log n) | O(n log n) | O(n) | Yes |

**Stable** means that items with equal keys keep their original order.

### 1. Bubble sort

```python
def bubble_sort(items):
    items = items[:]
    for end in range(len(items) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
                swapped = True
        if not swapped:            # already sorted: stop early
            break
    return items


print(bubble_sort([5, 2, 9, 1]))
```

Output:

```text
[1, 2, 5, 9]
```

### 2. Insertion sort

```python
def insertion_sort(items):
    items = items[:]
    for i in range(1, len(items)):
        value, position = items[i], i
        while position > 0 and items[position - 1] > value:
            items[position] = items[position - 1]     # make space
            position -= 1
        items[position] = value
    return items


print(insertion_sort([5, 2, 9, 1]))
```

Output:

```text
[1, 2, 5, 9]
```

It is very fast for short or nearly sorted lists.

### 3. Merge sort

```python
def merge_sort(items):
    if len(items) <= 1:
        return items[:]

    middle = len(items) // 2
    left, right = merge_sort(items[:middle]), merge_sort(items[middle:])

    # Merge two sorted lists with two pointers.
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:              # <= keeps it stable
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]


print(merge_sort([5, 2, 9, 1, 5]))
```

Output:

```text
[1, 2, 5, 5, 9]
```

### 4. Quicksort

```python
import random


def quick_sort(items):
    if len(items) <= 1:
        return items[:]
    # A random pivot makes the O(n²) case very unlikely.
    pivot = random.choice(items)
    smaller = [item for item in items if item < pivot]
    equal = [item for item in items if item == pivot]
    larger = [item for item in items if item > pivot]
    return quick_sort(smaller) + equal + quick_sort(larger)


print(quick_sort([5, 2, 9, 1, 5]))
```

Output:

```text
[1, 2, 5, 5, 9]
```

### 5. Custom order

```python
people = [("Bob", 30), ("Alice", 25), ("Carl", 30)]

# Age descending, then name ascending.
print(sorted(people, key=lambda person: (-person[1], person[0])))
```

Output:

```text
[('Bob', 30), ('Carl', 30), ('Alice', 25)]
```

---

# ⛰️ 16. Heap Problems

**A heap gives fast access to the smallest item: `heappush` and `heappop` take O(log n).**

### 1. The k-th largest value

```python
import heapq


def kth_largest(numbers, k):
    heap = []
    for number in numbers:
        heapq.heappush(heap, number)
        if len(heap) > k:
            heapq.heappop(heap)        # keep only the k largest
    return heap[0]


print(kth_largest([3, 2, 1, 5, 6, 4], 2))
```

Output:

```text
5
```

**Complexity:** O(n log k), with only k items in memory.

### 2. Minimum number of meeting rooms

```python
import heapq


def meeting_rooms(meetings):
    ends = []                                   # end times of used rooms
    for start, end in sorted(meetings):
        if ends and ends[0] <= start:
            heapq.heapreplace(ends, end)        # reuse the room that is free first
        else:
            heapq.heappush(ends, end)
    return len(ends)


print(meeting_rooms([(0, 30), (5, 10), (15, 20)]))
```

Output:

```text
2
```

---

# 🔗 17. Linked Lists

**A linked list is a chain of nodes in which each node knows only the next one.**

```text
[1 | •]──→[2 | •]──→[3 | None]
```

| Operation | List | Linked list |
|---|---|---|
| Access by index | O(1) | O(n) |
| Insert at the front | O(n) | O(1) |

### Helpers

```python
# linked.py
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def build(values):
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def to_list(head):
    values = []
    while head:
        values.append(head.value)
        head = head.next
    return values
```

### 1. Reverse

```python
from linked import build, to_list


def reverse(head):
    previous = None
    while head:
        # The right side is evaluated first, so no link is lost.
        head.next, previous, head = previous, head, head.next
    return previous


print(to_list(reverse(build([1, 2, 3]))), to_list(reverse(None)))
```

Output:

```text
[3, 2, 1] []
```

### 2. Middle node and cycle detection

**Idea:** a fast pointer moves two steps while a slow pointer moves one.

```python
from linked import build


def middle(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
    return slow.value


def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:             # the fast one has caught the slow one
            return True
    return False


print(middle(build([1, 2, 3, 4, 5])))

chain = build([1, 2, 3])
print(has_cycle(chain))
chain.next.next.next = chain         # connect the end with the start
print(has_cycle(chain))
```

Output:

```text
3
False
True
```

### 3. Merge two sorted lists

```python
from linked import Node, build, to_list


def merge(a, b):
    dummy = tail = Node(None)        # avoids a special case for the first node
    while a and b:
        if a.value <= b.value:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b
    return dummy.next


print(to_list(merge(build([1, 4]), build([2, 3, 5]))))
```

Output:

```text
[1, 2, 3, 4, 5]
```

### 4. Remove the n-th node from the end

```python
from linked import Node, build, to_list


def remove_from_end(head, n):
    dummy = Node(None, head)
    slow = fast = dummy
    for _ in range(n):               # create a distance of n nodes
        fast = fast.next
    while fast.next:
        slow, fast = slow.next, fast.next
    slow.next = slow.next.next
    return dummy.next


print(to_list(remove_from_end(build([1, 2, 3, 4]), 2)))
print(to_list(remove_from_end(build([1]), 1)))
```

Output:

```text
[1, 2, 4]
[]
```

---

# 🌳 18. Trees

**A binary tree consists of nodes with at most two children. In a binary *search* tree, everything on the left is smaller and everything on the right is larger.**

```text
        4
      ┌─┴─┐
      2   6
     ┌┴┐ ┌┴┐
     1 3 5 7
```

| Traversal | Order | Use |
|---|---|---|
| Preorder | node, left, right | Copy a tree |
| Inorder | left, node, right | Sorted values of a search tree |
| Postorder | left, right, node | Calculate from the children |
| Level order | level by level | Shortest distance to the root |

### Helpers

```python
# tree.py
class Tree:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def example():
    return Tree(4, Tree(2, Tree(1), Tree(3)), Tree(6, Tree(5), Tree(7)))
```

### 1. Traversals

```python
from collections import deque

from tree import example


def inorder(node):
    if node is None:
        return []
    return inorder(node.left) + [node.value] + inorder(node.right)


def levels(root):
    result = []
    queue = deque([root] if root else [])
    while queue:
        # len(queue) is the number of nodes on this level.
        level = [queue.popleft() for _ in range(len(queue))]
        result.append([node.value for node in level])
        queue.extend(child for node in level
                     for child in (node.left, node.right) if child)
    return result


print(inorder(example()))
print(levels(example()))
```

Output:

```text
[1, 2, 3, 4, 5, 6, 7]
[[4], [2, 6], [1, 3, 5, 7]]
```

### 2. Depth, balance, and mirror

```python
from tree import Tree, example


def depth(node):
    if node is None:
        return 0
    return 1 + max(depth(node.left), depth(node.right))


def is_balanced(node):

    def check(node):
        """Return the depth, or -1 if a subtree is not balanced."""
        if node is None:
            return 0
        left, right = check(node.left), check(node.right)
        if left < 0 or right < 0 or abs(left - right) > 1:
            return -1
        return 1 + max(left, right)

    return check(node) >= 0


def invert(node):
    if node:
        node.left, node.right = invert(node.right), invert(node.left)
    return node


print(depth(example()), is_balanced(example()))
print(is_balanced(Tree(1, Tree(2, Tree(3)))))
print(invert(example()).left.value)
```

Output:

```text
3 True
False
6
```

### 3. Is it a valid binary search tree?

**Trap:** comparing only a node with its direct children is not enough. Pass the allowed range down.

```python
from tree import Tree, example


def is_search_tree(node, low=float("-inf"), high=float("inf")):
    if node is None:
        return True
    return (
        low < node.value < high
        and is_search_tree(node.left, low, node.value)
        and is_search_tree(node.right, node.value, high)
    )


print(is_search_tree(example()))
# 3 fits its parent 6, but everything on the right of 5 must be larger than 5.
print(is_search_tree(Tree(5, Tree(4), Tree(6, Tree(3), Tree(7)))))
```

Output:

```text
True
False
```

### 4. Insert and search

```python
from tree import Tree


def insert(node, value):
    if node is None:
        return Tree(value)
    if value < node.value:
        node.left = insert(node.left, value)
    elif value > node.value:
        node.right = insert(node.right, value)
    return node


def contains(node, value):
    while node and node.value != value:
        node = node.left if value < node.value else node.right
    return node is not None


root = None
for value in (5, 3, 8, 4):
    root = insert(root, value)
print(contains(root, 4), contains(root, 9))
```

Output:

```text
True False
```

**Complexity:** O(log n) in a balanced tree, O(n) in a degenerated one.

### 5. Lowest common ancestor

```python
from tree import example


def common_ancestor(node, a, b):
    if node is None or node.value in (a, b):
        return node
    left = common_ancestor(node.left, a, b)
    right = common_ancestor(node.right, a, b)
    if left and right:              # one on each side: this is the meeting point
        return node
    return left or right


print(common_ancestor(example(), 1, 3).value, common_ancestor(example(), 1, 7).value)
```

Output:

```text
2 4
```

---

# 🕸️ 19. Graphs

**A graph consists of nodes and connections. In Python it is usually stored as a dictionary: node → neighbours.**

```text
BFS (queue) → level by level → shortest path without weights
DFS (stack or recursion) → as deep as possible → connectivity, cycles, ordering
```

Always remember visited nodes, otherwise a cycle never ends.

### 1. Shortest path with BFS

```python
from collections import deque


def shortest_path(graph, start, goal):
    previous = {start: None}                   # also works as "visited"
    queue = deque([start])

    while queue:
        node = queue.popleft()
        if node == goal:
            path = []
            while node is not None:            # walk back to the start
                path.append(node)
                node = previous[node]
            return path[::-1]
        for neighbour in graph[node]:
            if neighbour not in previous:
                previous[neighbour] = node
                queue.append(neighbour)
    return None


graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": ["E"], "E": [], "X": []}
print(shortest_path(graph, "A", "E"), shortest_path(graph, "A", "X"))
```

Output:

```text
['A', 'B', 'D', 'E'] None
```

### 2. Number of islands

**Idea:** the grid is a graph; every cell is connected with four neighbours.

```python
def count_islands(grid):
    land = {(r, c) for r, row in enumerate(grid) for c, cell in enumerate(row) if cell == "1"}
    islands = 0

    while land:
        islands += 1
        stack = [land.pop()]
        while stack:                           # remove the complete island
            r, c = stack.pop()
            for neighbour in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if neighbour in land:
                    land.remove(neighbour)
                    stack.append(neighbour)
    return islands


print(count_islands(["11000", "11000", "00100", "00011"]))
```

Output:

```text
3
```

### 3. Course order (topological sort)

**Problem:** Find an order that respects all requirements, or detect a cycle.

```python
from collections import deque


def course_order(requirements):
    """requirements: course → courses that must be finished before."""
    open_count = {course: len(before) for course, before in requirements.items()}
    unlocks = {course: [] for course in requirements}
    for course, before in requirements.items():
        for needed in before:
            unlocks[needed].append(course)

    ready = deque(course for course, count in open_count.items() if count == 0)
    order = []
    while ready:
        course = ready.popleft()
        order.append(course)
        for following in unlocks[course]:
            open_count[following] -= 1
            if open_count[following] == 0:
                ready.append(following)

    # If a course is left over, there is a cycle.
    return order if len(order) == len(requirements) else None


print(course_order({"python": [], "sql": [], "ml": ["python", "sql"], "ai": ["ml"]}))
print(course_order({"a": ["b"], "b": ["a"]}))
```

Output:

```text
['python', 'sql', 'ml', 'ai']
None
```

### 4. Dijkstra: shortest path with weights

**Condition:** no negative weights.

```python
import heapq


def dijkstra(graph, start):
    distances = {start: 0}
    heap = [(0, start)]

    while heap:
        distance, node = heapq.heappop(heap)   # always the nearest open node
        if distance > distances[node]:
            continue                           # an outdated entry
        for neighbour, weight in graph[node].items():
            candidate = distance + weight
            if candidate < distances.get(neighbour, float("inf")):
                distances[neighbour] = candidate
                heapq.heappush(heap, (candidate, neighbour))
    return distances


roads = {"A": {"B": 4, "C": 1}, "B": {"D": 1}, "C": {"B": 2, "D": 5}, "D": {}}
print(dijkstra(roads, "A"))
```

Output:

```text
{'A': 0, 'B': 3, 'C': 1, 'D': 4}
```

**Complexity:** O((V + E) log V) for V nodes and E connections.

---

# 🧮 20. Dynamic Programming

**Dynamic programming solves every subproblem once, stores the result, and builds the complete answer from stored results.**
It works when the same subproblems appear again and again and when the best solution consists of best partial solutions.

### Five steps

```text
1. State       → what does dp[i] mean, in one sentence?
2. Transition  → how is dp[i] built from smaller states?
3. Base case   → which states are known at once?
4. Order       → which states must be ready first?
5. Answer      → which state is the result?
```

### 1. Climbing stairs: three versions

**Problem:** You climb 1 or 2 steps at a time. How many ways are there for n steps?

```python
from functools import cache


# Top-down: recursion + memory.
@cache
def ways_recursive(n):
    if n <= 1:
        return 1
    return ways_recursive(n - 1) + ways_recursive(n - 2)


# Bottom-up: fill a table from small to large.
def ways_table(n):
    dp = [1] * (n + 1)
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]


# Only the last two values are needed: O(1) memory.
def ways(n):
    previous, current = 1, 1
    for _ in range(n - 1):
        previous, current = current, previous + current
    return current


print(ways_recursive(10), ways_table(10), ways(10))
```

Output:

```text
89 89 89
```

Without a cache, the recursive version needs O(2ⁿ) calls.

### 2. Coin change

**Problem:** What is the smallest number of coins for an amount?

```python
def coin_change(coins, amount):
    # dp[a] = smallest number of coins for the amount a
    dp = [0] + [float("inf")] * amount
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] != float("inf") else -1


print(coin_change([1, 3, 4], 6), coin_change([2], 3))
```

Output:

```text
2 -1
```

A greedy solution takes 4 + 1 + 1 (three coins), but 3 + 3 needs only two.

### 3. House robber

**Problem:** Maximize the sum without taking two neighbours.

```python
def best_sum(values):
    skip = take = 0                # best result without / with the last house
    for value in values:
        skip, take = max(skip, take), skip + value
    return max(skip, take)


print(best_sum([2, 7, 9, 3, 1]), best_sum([]))
```

Output:

```text
12 0
```

### 4. Knapsack

**Problem:** Choose items with the highest value within a weight limit. Each item can be used once.

```python
def knapsack(items, capacity):
    """items: list of (weight, value)."""
    dp = [0] * (capacity + 1)
    for weight, value in items:
        # Backwards, so that the same item is not used twice.
        for limit in range(capacity, weight - 1, -1):
            dp[limit] = max(dp[limit], dp[limit - weight] + value)
    return dp[capacity]


print(knapsack([(1, 1), (3, 4), (4, 5), (5, 7)], 7))
```

Output:

```text
9
```

### 5. Longest common subsequence

```python
def common_subsequence(a, b):
    # dp[i][j] = result for the first i characters of a and j of b
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i, x in enumerate(a, start=1):
        for j, y in enumerate(b, start=1):
            if x == y:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[-1][-1]


print(common_subsequence("abcde", "ace"))
```

Output:

```text
3
```

This idea is used in `git diff` and in DNA comparison.

### 6. Longest increasing subsequence

```python
from bisect import bisect_left


def increasing_subsequence(numbers):
    # tails[k] = smallest possible end of an increasing sequence of length k + 1
    tails = []
    for number in numbers:
        position = bisect_left(tails, number)
        tails[position:position + 1] = [number]      # replace or append
    return len(tails)


print(increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]))
```

Output:

```text
4
```

**Complexity:** O(n log n).

---

# 🧪 21. Complete Practical Example

An LRU cache is a famous interview problem that combines two data structures: a dictionary for fast access and a doubly linked list for the order of use.

```python
class _Entry:
    __slots__ = ("key", "value", "previous", "next")

    def __init__(self, key=None, value=None):
        self.key, self.value = key, value
        self.previous = self.next = None


class LRUCache:
    """Keep the most recently used entries. All operations are O(1)."""

    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self._capacity = capacity
        self._entries = {}                       # key → entry

        # Two dummy entries: no special cases at the ends.
        self._oldest, self._newest = _Entry(), _Entry()
        self._oldest.next, self._newest.previous = self._newest, self._oldest

    def _remove(self, entry):
        entry.previous.next = entry.next
        entry.next.previous = entry.previous

    def _add_newest(self, entry):
        last = self._newest.previous
        last.next = entry
        entry.previous, entry.next = last, self._newest
        self._newest.previous = entry

    def get(self, key, default=None):
        entry = self._entries.get(key)
        if entry is None:
            return default
        self._remove(entry)                      # used now → becomes the newest
        self._add_newest(entry)
        return entry.value

    def put(self, key, value):
        if key in self._entries:
            self._remove(self._entries[key])
        elif len(self._entries) == self._capacity:
            oldest = self._oldest.next
            self._remove(oldest)
            del self._entries[oldest.key]        # this is why an entry knows its key

        entry = self._entries[key] = _Entry(key, value)
        self._add_newest(entry)


cache = LRUCache(2)
cache.put("a", 1)
cache.put("b", 2)
print(cache.get("a"))      # "a" is now newer than "b"
cache.put("c", 3)          # removes "b"
print(cache.get("b"), cache.get("a"), cache.get("c"))
```

Output:

```text
1
None 1 3
```

### Test it against a simple model

Compare the fast solution with a slow but obviously correct one on many random inputs. This finds errors that hand-written examples miss.

```python
import random
from collections import OrderedDict


def reference_run(operations, capacity):
    data, results = OrderedDict(), []
    for name, key in operations:
        if name == "put":
            data[key] = key * 10
            data.move_to_end(key)
            if len(data) > capacity:
                data.popitem(last=False)
        else:
            results.append(data.get(key))
            if key in data:
                data.move_to_end(key)
    return results


def cache_run(operations, capacity):
    cache, results = LRUCache(capacity), []
    for name, key in operations:
        if name == "put":
            cache.put(key, key * 10)
        else:
            results.append(cache.get(key))
    return results


random.seed(1)
for _ in range(200):
    operations = [
        (random.choice(["put", "get"]), random.randrange(6)) for _ in range(50)
    ]
    assert cache_run(operations, 3) == reference_run(operations, 3)

print("200 random tests passed")
```

Output:

```text
200 random tests passed
```

### Concepts Used

```text
Hash table          → O(1) access
Doubly linked list  → O(1) removal from the middle
Dummy nodes         → no special cases
Random testing      → compare with a simple model
```

In real projects use `functools.lru_cache` or `OrderedDict`.

---

# ⚠️ 22. Common Mistakes

```text
❌ Writing code before understanding the problem
❌ Forgetting the empty input
❌ Off-by-one errors: < or <= in a binary search
❌ list.pop(0) or "x in list" inside a loop
❌ Appending the shared list instead of a copy in backtracking
❌ No visited set in a graph
❌ A recursion without a base case
❌ [[0] * n] * m for a table
❌ BFS for weighted graphs, Dijkstra with negative weights
❌ Greedy without a proof
❌ Changing the input without saying so
❌ Silence: an interviewer cannot see your thoughts
```

---

# 🌍 23. Real-Life Project Applications

```text
Hashing
→ Caches, indexes, deduplication

Sliding window
→ Rate limiting, moving averages

Stack
→ Undo, parsers, call stacks

Queue
→ Background jobs, message processing

Binary search
→ Database indexes, git bisect

Heap
→ Schedulers, top-k reports

Trees
→ File systems, HTML, database indexes

Graphs
→ Navigation, recommendations, build order

Dynamic programming
→ Text comparison, planning, pricing
```

---

# 🎤 24. Interview Perspective

### When do you use a dictionary instead of sorting?

When you need only membership, counts, or partners: O(n) instead of O(n log n), but with extra memory.

### BFS or DFS?

BFS finds the shortest path without weights. DFS needs less memory in wide graphs and fits recursive problems.

### Recursion or iteration?

Recursion is natural for trees. Iteration avoids the recursion limit and is usually faster in Python.

### How do you recognise dynamic programming?

The problem asks for a number of ways or an optimum, and a simple recursion solves the same subproblem repeatedly.

### Why is quicksort often fast although its worst case is O(n²)?

The average case is O(n log n) with small constant costs, and a random pivot makes the worst case very unlikely.

### What is amortized O(1)?

Single operations may be expensive, but the average over many operations is constant, as with `list.append()`.

---

# 🧪 25. Final Self-Test — 35 Questions

> **Rule:** For every question, name the pattern and the complexity before you write code.

```text
1. Write FizzBuzz without a special case for 15.

2. Why is it enough to test divisors up to the square root?

3. Check a palindrome that contains punctuation.

4. Check two words for an anagram in O(n).

5. Find the first character that is not repeated.

6. Find the second largest value in one pass.

7. Explain Kadane's algorithm in one sentence.

8. Merge overlapping intervals.

9. Solve two sum in O(n).

10. Which key groups anagrams?

11. What is a prefix sum good for?

12. Why does the longest-consecutive solution take only O(n)?

13. When can you use two opposite pointers?

14. Why do we move the lower border in the container problem?

15. When does a sliding window shrink?

16. Why are brackets checked with a stack?

17. What is a monotonic stack?

18. Build a queue from two stacks.

19. Name the three parts of a recursive solution.

20. Why must backtracking save a copy?

21. Write a binary search without an off-by-one error.

22. What does "binary search on the answer" mean?

23. Compare merge sort and quicksort.

24. What does stable mean?

25. How do you find the k largest values efficiently?

26. Reverse a linked list.

27. How does cycle detection work?

28. Why do dummy nodes help?

29. Which traversal of a search tree is sorted?

30. Why is comparing only direct children not enough for a search tree?

31. Why does BFS find the shortest path?

32. How does a topological sort detect a cycle?

33. What is the condition for Dijkstra?

34. Name the five steps of dynamic programming.

35. Why does greedy fail for the coins 1, 3, and 4?
```

---

# 🏋️ 26. Extra Practice Problems

Solve these without help. A short solution for some of them follows.

| # | Problem | Pattern | Level |
|---|---|---|---|
| 1 | Count the vowels in a text | Loop | Easy |
| 2 | Find all duplicates in a list | Set | Easy |
| 3 | Convert a Roman number to an integer | Dictionary | Easy |
| 4 | Best time to buy and sell once | One pass | Easy |
| 5 | Majority element (more than n / 2) | Counting | Easy |
| 6 | Decode a string such as `3[ab]` | Stack | Medium |
| 7 | Spiral order of a matrix | Simulation | Medium |
| 8 | Smallest subarray with sum ≥ k | Sliding window | Medium |
| 9 | Word search in a grid | Backtracking | Medium |
| 10 | Edit distance of two words | Dynamic programming | Hard |
| 11 | Merge k sorted lists | Heap | Hard |
| 12 | Median of a data stream | Two heaps | Hard |

### Solutions for 3, 4, 6, 8, and 10

```python
# 3. A smaller symbol before a larger one is subtracted.
def roman_to_int(text):
    values = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = previous = 0
    for symbol in reversed(text):
        value = values[symbol]
        total += value if value >= previous else -value
        previous = max(previous, value)
    return total


# 4. Remember the lowest price so far.
def best_profit(prices):
    lowest, best = float("inf"), 0
    for price in prices:
        lowest = min(lowest, price)
        best = max(best, price - lowest)
    return best


# 6. At "[" save the current state; at "]" return to it.
def decode(text):
    stack, current, number = [], "", 0
    for character in text:
        if character.isdigit():
            number = number * 10 + int(character)
        elif character == "[":
            stack.append((current, number))
            current, number = "", 0
        elif character == "]":
            before, times = stack.pop()
            current = before + current * times
        else:
            current += character
    return current


# 8. Grow to the right; shrink while the condition is fulfilled.
def shortest_window(numbers, k):
    start = total = 0
    best = float("inf")
    for end, number in enumerate(numbers):
        total += number
        while total >= k:
            best = min(best, end - start + 1)
            total -= numbers[start]
            start += 1
    return 0 if best == float("inf") else best


# 10. dp row: cost to change a prefix of a into every prefix of b.
def edit_distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, start=1):
        diagonal, row[0] = row[0], i
        for j, y in enumerate(b, start=1):
            diagonal, row[j] = row[j], min(
                row[j] + 1,               # delete
                row[j - 1] + 1,           # insert
                diagonal + (x != y),      # replace or keep
            )
    return row[-1]


print(roman_to_int("MCMXCIV"), best_profit([7, 1, 5, 3, 6, 4]))
print(decode("3[a2[c]]x"), shortest_window([2, 3, 1, 2, 4, 3], 7))
print(edit_distance("kitten", "sitting"))
```

Output:

```text
1994 5
accaccaccx 2
3
```

---

# 📅 27. Four-Week Practice Plan

| Week | Topics | Goal |
|---|---|---|
| 1 | Beginner, strings, arrays, hashing, sets | 3 easy problems a day |
| 2 | Two pointers, window, stack, searching, sorting | 2 problems a day |
| 3 | Recursion, backtracking, linked lists, trees | 2 problems a day |
| 4 | Graphs, heaps, dynamic programming | 1 medium problem a day + repetition |

### Keep an error log

```text
Date | Problem | Pattern | What went wrong | Repeat on
```

Your own mistakes are the best revision material.

---

# ⚡ 28. Quick Revision

```text
SEEN BEFORE?
→ Set

COUNT / GROUP
→ Dictionary

SORTED
→ Two pointers or binary search

CONTINUOUS PART
→ Sliding window

MATCHING
→ Stack

SHORTEST, NO WEIGHTS
→ BFS

SHORTEST, WEIGHTS
→ Dijkstra

ORDER WITH REQUIREMENTS
→ Topological sort

K LARGEST
→ Heap

ALL COMBINATIONS
→ Backtracking

WAYS / OPTIMUM
→ Dynamic programming

TREE
→ Recursion

LINKED LIST
→ Dummy node, slow and fast

EDGE CASES
→ Empty, one, duplicates, extreme
```

---

# 🧠 29. Final Mental Model

```text
Problem
   │
   ↓
Simple solution that surely works
   │
   ↓
Where is repeated work?
   │
   ├── searching again  → dictionary / set
   ├── summing again    → window / prefix sum
   ├── comparing again  → sorting / two pointers
   └── solving again    → memoization / table
   │
   ↓
Better complexity
   │
   ↓
Clean code → edge cases → explanation
```

---

# ✅ 30. Chapter Completion Checklist

```text
METHOD
☐ I restate the problem first.
☐ I state the complexity.
☐ I test edge cases.

PATTERNS
☐ Hashing
☐ Two pointers
☐ Sliding window
☐ Stack and queue
☐ Recursion
☐ Backtracking
☐ Binary search
☐ Sorting
☐ Heap

DATA STRUCTURES
☐ Linked list
☐ Tree
☐ Graph

DYNAMIC PROGRAMMING
☐ Memoization
☐ Tabulation
☐ Five steps

REVISION
☐ I ran 22_Revision_Python_Coding_Practice.py.
☐ I can answer the 35 self-test questions.
```

---

# 🏁 31. End of the Course

You have reached the last chapter of **Python Engineering — Master Revision**.

```text
Foundation → Core Python → Data Structures → Functions → OOP
   ↓
Modules → Exceptions → Standard Library → Functional Python
   ↓
Iterators → Internals → Modern Python → Context Managers → Concurrency
   ↓
Databases → Testing → Professional Practice
   ↓
Data Engineering → AI & ML → Project Structure
   ↓
Interviews → Coding Practice
```

### What now?

1. Build one real project and put it into the structure of Chapter 20.
2. Read one revision file every week.
3. Solve a few problems every week instead of many on one day.
4. Explain a topic to someone else. It shows you what you do not understand yet.

**Back to the overview:** [`00_Python_Roadmap.md`](../00_README/00_Python_Roadmap.md)

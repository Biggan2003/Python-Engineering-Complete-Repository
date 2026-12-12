"""
Python Engineering - 22. Revision: Python Coding Practice

Purpose
    One short, tested solution for every important problem pattern.
    Read "22_Python_Coding_Practice.md" before.

How to use
    python 22_Revision_Python_Coding_Practice.py          run all tests
    python 22_Revision_Python_Coding_Practice.py graph    only tests with "graph"

How to practise
    1. Delete the body of one function and keep its docstring.
    2. Write the solution again from memory.
    3. Run the file. The tests tell you whether it is correct.
"""

import heapq
import sys
from bisect import bisect_left
from collections import Counter, defaultdict, deque
from functools import cache

# ============================================================
# 1. Beginner
# ============================================================


def fizz_buzz(n):
    """1..n with Fizz for 3, Buzz for 5, FizzBuzz for both. O(n)"""
    return [
        "Fizz" * (i % 3 == 0) + "Buzz" * (i % 5 == 0) or str(i)
        for i in range(1, n + 1)
    ]


def is_prime(number):
    """Test divisors up to the square root. O(sqrt n)"""
    if number < 2:
        return False
    return all(number % d for d in range(2, int(number ** 0.5) + 1))


def gcd(a, b):
    """Euclid's algorithm. O(log n)"""
    while b:
        a, b = b, a % b
    return a


# ============================================================
# 2. Strings
# ============================================================


def is_palindrome(text):
    """Ignore case and punctuation. O(n)"""
    cleaned = [c.lower() for c in text if c.isalnum()]
    return cleaned == cleaned[::-1]


def is_anagram(a, b):
    """Same letters, same counts. O(n)"""
    return Counter(a) == Counter(b)


# ============================================================
# 3. Lists and arrays
# ============================================================


def max_subarray(numbers):
    """Kadane: continue the old part or start again. O(n)"""
    best = current = numbers[0]
    for number in numbers[1:]:
        current = max(number, current + number)
        best = max(best, current)
    return best


def merge_intervals(intervals):
    """Sort, then extend the last interval or add a new one. O(n log n)"""
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], end)
        else:
            merged.append([start, end])
    return merged


# ============================================================
# 4. Hashing and sets
# ============================================================


def two_sum(numbers, target):
    """Remember value -> index. O(n)"""
    seen = {}
    for index, number in enumerate(numbers):
        if target - number in seen:
            return [seen[target - number], index]
        seen[number] = index
    return []


def group_anagrams(words):
    """The sorted word is the common key. O(n * k log k)"""
    groups = defaultdict(list)
    for word in words:
        groups["".join(sorted(word))].append(word)
    return list(groups.values())


def longest_consecutive(numbers):
    """Count only from the start of each sequence. O(n)"""
    values, best = set(numbers), 0
    for value in values:
        if value - 1 not in values:
            length = 1
            while value + length in values:
                length += 1
            best = max(best, length)
    return best


# ============================================================
# 5. Two pointers and sliding window
# ============================================================


def pair_sum_sorted(numbers, target):
    """Move the pointer that brings the sum closer. O(n)"""
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return left, right
        if total < target:
            left += 1
        else:
            right -= 1
    return None


def longest_unique_substring(text):
    """Jump behind the previous occurrence. O(n)"""
    last_seen, start, best = {}, 0, 0
    for end, character in enumerate(text):
        if last_seen.get(character, -1) >= start:
            start = last_seen[character] + 1
        last_seen[character] = end
        best = max(best, end - start + 1)
    return best


# ============================================================
# 6. Stack
# ============================================================


def is_balanced(text):
    """Every closing bracket must match the last open one. O(n)"""
    partner = {")": "(", "]": "[", "}": "{"}
    stack = []
    for character in text:
        if character in "([{":
            stack.append(character)
        elif character in partner and (not stack or stack.pop() != partner[character]):
            return False
    return not stack


def warmer_days(temperatures):
    """Monotonic stack with the days that still wait. O(n)"""
    result, waiting = [0] * len(temperatures), []
    for day, temperature in enumerate(temperatures):
        while waiting and temperatures[waiting[-1]] < temperature:
            earlier = waiting.pop()
            result[earlier] = day - earlier
        waiting.append(day)
    return result


# ============================================================
# 7. Recursion and backtracking
# ============================================================


def flatten(items):
    """Nested lists to one flat list. O(n)"""
    result = []
    for item in items:
        result.extend(flatten(item) if isinstance(item, list) else [item])
    return result


def subsets(items):
    """Choose, explore, un-choose. O(n * 2^n)"""
    result, current = [], []

    def explore(start):
        result.append(current.copy())
        for i in range(start, len(items)):
            current.append(items[i])
            explore(i + 1)
            current.pop()

    explore(0)
    return result


# ============================================================
# 8. Searching and sorting
# ============================================================


def binary_search(items, target):
    """Halve the sorted range in every step. O(log n)"""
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


def merge_sort(items):
    """Divide, sort both halves, merge. O(n log n)"""
    if len(items) <= 1:
        return items[:]
    middle = len(items) // 2
    left, right = merge_sort(items[:middle]), merge_sort(items[middle:])
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]


def kth_largest(numbers, k):
    """Keep only the k largest values in a heap. O(n log k)"""
    heap = []
    for number in numbers:
        heapq.heappush(heap, number)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]


# ============================================================
# 9. Linked lists
# ============================================================


class Node:
    def __init__(self, value, next=None):
        self.value, self.next = value, next


def build_list(values):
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


def reverse_list(head):
    """Turn every link around. O(n), O(1) memory"""
    previous = None
    while head:
        head.next, previous, head = previous, head, head.next
    return previous


def has_cycle(head):
    """The fast pointer catches the slow one. O(n), O(1) memory"""
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            return True
    return False


# ============================================================
# 10. Trees
# ============================================================


class Tree:
    def __init__(self, value, left=None, right=None):
        self.value, self.left, self.right = value, left, right


def tree_depth(node):
    """1 + the deeper child. O(n)"""
    return 1 + max(tree_depth(node.left), tree_depth(node.right)) if node else 0


def tree_levels(root):
    """BFS, one level at a time. O(n)"""
    result, queue = [], deque([root] if root else [])
    while queue:
        level = [queue.popleft() for _ in range(len(queue))]
        result.append([node.value for node in level])
        queue.extend(c for node in level for c in (node.left, node.right) if c)
    return result


def is_search_tree(node, low=float("-inf"), high=float("inf")):
    """Pass the allowed range down. O(n)"""
    return node is None or (
        low < node.value < high
        and is_search_tree(node.left, low, node.value)
        and is_search_tree(node.right, node.value, high)
    )


# ============================================================
# 11. Graphs
# ============================================================


def graph_shortest_path(graph, start, goal):
    """BFS without weights. O(V + E)"""
    previous, queue = {start: None}, deque([start])
    while queue:
        node = queue.popleft()
        if node == goal:
            path = []
            while node is not None:
                path.append(node)
                node = previous[node]
            return path[::-1]
        for neighbour in graph[node]:
            if neighbour not in previous:
                previous[neighbour] = node
                queue.append(neighbour)
    return None


def graph_dijkstra(graph, start):
    """Always continue with the nearest node. O((V + E) log V)"""
    distances, heap = {start: 0}, [(0, start)]
    while heap:
        distance, node = heapq.heappop(heap)
        if distance > distances[node]:
            continue
        for neighbour, weight in graph[node].items():
            candidate = distance + weight
            if candidate < distances.get(neighbour, float("inf")):
                distances[neighbour] = candidate
                heapq.heappush(heap, (candidate, neighbour))
    return distances


def graph_topological_order(requirements):
    """Take nodes without open requirements; None means a cycle. O(V + E)"""
    open_count = {node: len(before) for node, before in requirements.items()}
    unlocks = defaultdict(list)
    for node, before in requirements.items():
        for needed in before:
            unlocks[needed].append(node)
    ready = deque(node for node, count in open_count.items() if count == 0)
    order = []
    while ready:
        node = ready.popleft()
        order.append(node)
        for following in unlocks[node]:
            open_count[following] -= 1
            if open_count[following] == 0:
                ready.append(following)
    return order if len(order) == len(requirements) else None


# ============================================================
# 12. Dynamic programming
# ============================================================


@cache
def climb_stairs(n):
    """ways(n) = ways(n - 1) + ways(n - 2). O(n)"""
    return 1 if n <= 1 else climb_stairs(n - 1) + climb_stairs(n - 2)


def coin_change(coins, amount):
    """dp[a] = smallest number of coins for a. O(amount * coins)"""
    dp = [0] + [float("inf")] * amount
    for a in range(1, amount + 1):
        for coin in coins:
            if coin <= a:
                dp[a] = min(dp[a], dp[a - coin] + 1)
    return dp[amount] if dp[amount] != float("inf") else -1


def common_subsequence(a, b):
    """Equal: diagonal + 1; different: the better neighbour. O(n * m)"""
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i, x in enumerate(a, start=1):
        for j, y in enumerate(b, start=1):
            dp[i][j] = dp[i - 1][j - 1] + 1 if x == y else max(dp[i - 1][j], dp[i][j - 1])
    return dp[-1][-1]


def increasing_subsequence(numbers):
    """Smallest possible end for every length. O(n log n)"""
    tails = []
    for number in numbers:
        position = bisect_left(tails, number)
        tails[position:position + 1] = [number]
    return len(tails)


# ============================================================
# 13. Tests
# ============================================================


def test_beginner():
    assert fizz_buzz(5) == ["1", "2", "Fizz", "4", "Buzz"]
    assert fizz_buzz(15)[-1] == "FizzBuzz"
    assert [n for n in range(12) if is_prime(n)] == [2, 3, 5, 7, 11]
    assert (gcd(48, 18), gcd(7, 5), gcd(5, 0)) == (6, 1, 5)


def test_strings():
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert is_palindrome("") and not is_palindrome("ab")
    assert is_anagram("listen", "silent") and not is_anagram("aab", "abb")


def test_arrays():
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert max_subarray([-3, -1]) == -1
    assert merge_intervals([[8, 10], [1, 3], [2, 6]]) == [[1, 6], [8, 10]]
    assert merge_intervals([]) == []


def test_hashing():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 3], 6) == [0, 1] and two_sum([1], 2) == []
    assert group_anagrams(["eat", "tan", "tea"]) == [["eat", "tea"], ["tan"]]
    assert longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
    assert longest_consecutive([]) == 0


def test_two_pointers_and_window():
    assert pair_sum_sorted([1, 3, 4, 6, 9], 10) == (0, 4)
    assert pair_sum_sorted([1, 2], 9) is None
    assert [longest_unique_substring(t) for t in ("abcabcbb", "abba", "")] == [3, 2, 0]


def test_stack():
    assert is_balanced("{[()]}") and is_balanced("")
    assert not any(map(is_balanced, ["(]", "((", ")"]))
    assert warmer_days([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]


def test_recursion():
    assert flatten([1, [2, [3, []]], 4]) == [1, 2, 3, 4]
    assert subsets([1, 2]) == [[], [1], [1, 2], [2]]


def test_searching_and_sorting():
    data = [5, 2, 9, 1, 5]
    assert merge_sort(data) == sorted(data) and merge_sort([]) == []
    assert data == [5, 2, 9, 1, 5]                 # the input is unchanged
    assert binary_search([1, 3, 5, 7, 9], 7) == 3
    assert binary_search([1, 3], 2) == binary_search([], 1) == -1
    assert kth_largest([3, 2, 1, 5, 6, 4], 2) == 5


def test_linked_lists():
    assert to_list(reverse_list(build_list([1, 2, 3]))) == [3, 2, 1]
    assert reverse_list(None) is None
    chain = build_list([1, 2, 3])
    assert not has_cycle(chain)
    chain.next.next.next = chain
    assert has_cycle(chain)


def test_trees():
    root = Tree(4, Tree(2, Tree(1), Tree(3)), Tree(6))
    assert (tree_depth(root), tree_depth(None)) == (3, 0)
    assert tree_levels(root) == [[4], [2, 6], [1, 3]] and tree_levels(None) == []
    assert is_search_tree(root)
    assert not is_search_tree(Tree(5, Tree(4), Tree(6, Tree(3), Tree(7))))


def test_graphs():
    graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": [], "X": []}
    assert graph_shortest_path(graph, "A", "D") == ["A", "B", "D"]
    assert graph_shortest_path(graph, "A", "X") is None
    roads = {"A": {"B": 4, "C": 1}, "B": {"D": 1}, "C": {"B": 2, "D": 5}, "D": {}}
    assert graph_dijkstra(roads, "A") == {"A": 0, "B": 3, "C": 1, "D": 4}
    assert graph_topological_order({"ml": ["python"], "python": []}) == ["python", "ml"]
    assert graph_topological_order({"a": ["b"], "b": ["a"]}) is None


def test_dynamic_programming():
    assert climb_stairs(10) == 89
    assert (coin_change([1, 3, 4], 6), coin_change([2], 3), coin_change([1], 0)) == (2, -1, 0)
    assert common_subsequence("abcde", "ace") == 3 and common_subsequence("", "a") == 0
    assert increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18]) == 4


def main(argv):
    word = argv[0].lower() if argv else ""
    tests = {
        name.removeprefix("test_"): function
        for name, function in globals().items()
        if name.startswith("test_") and word in name
    }
    if not tests:
        print(f"no tests contain {word!r}")
        return 2

    failed = 0
    for name, function in tests.items():
        try:
            function()
            print(f"PASS  {name}")
        except Exception as error:
            failed += 1
            print(f"FAIL  {name}: {type(error).__name__} {error}")

    print(f"\n{len(tests) - failed}/{len(tests)} groups passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

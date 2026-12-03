# interview-prep-python

[![CI](https://github.com/NSiguero/interview-prep-python/actions/workflows/ci.yml/badge.svg)](https://github.com/NSiguero/interview-prep-python/actions/workflows/ci.yml)

My interview prep notes: 15 classic problems by pattern, each with the idea, complexity and tests.

## Quick start

```bash
docker build -t interview-prep-python . && docker run --rm interview-prep-python
```

That runs ruff, mypy (strict) and the full pytest suite inside the container. Natively (Python 3.12+):

```bash
python -m venv .venv && source .venv/bin/activate   # Windows cmd/PowerShell: .venv\Scripts\activate, Git Bash: source .venv/Scripts/activate
pip install -e ".[dev]" && python -m ruff check . && python -m mypy && python -m pytest
```

Python 3.12+, fully typed, pytest. One module per problem, folders by pattern, one test file each.

## Problems

| # | Problem | Pattern | Time | Space | File |
|---|---------|---------|------|-------|------|
| 1 | Two Sum | Hash map | O(n) | O(n) | [src/interview_prep/hashing/two_sum.py](src/interview_prep/hashing/two_sum.py) |
| 2 | Group Anagrams | Hash map | O(n k log k) | O(n k) | [src/interview_prep/hashing/group_anagrams.py](src/interview_prep/hashing/group_anagrams.py) |
| 3 | Valid Palindrome | Two pointers | O(n) | O(1) | [src/interview_prep/twopointers/valid_palindrome.py](src/interview_prep/twopointers/valid_palindrome.py) |
| 4 | Container With Most Water | Two pointers | O(n) | O(1) | [src/interview_prep/twopointers/container_with_most_water.py](src/interview_prep/twopointers/container_with_most_water.py) |
| 5 | Longest Substring Without Repeating Characters | Sliding window | O(n) | O(min(n, alphabet)) | [src/interview_prep/slidingwindow/longest_substring_no_repeat.py](src/interview_prep/slidingwindow/longest_substring_no_repeat.py) |
| 6 | Valid Parentheses | Stack | O(n) | O(n) | [src/interview_prep/stack/valid_parentheses.py](src/interview_prep/stack/valid_parentheses.py) |
| 7 | Daily Temperatures | Monotonic stack | O(n) | O(n) | [src/interview_prep/stack/daily_temperatures.py](src/interview_prep/stack/daily_temperatures.py) |
| 8 | Search in Rotated Sorted Array | Binary search | O(log n) | O(1) | [src/interview_prep/binarysearch/search_rotated_array.py](src/interview_prep/binarysearch/search_rotated_array.py) |
| 9 | Reverse Linked List | Linked list | O(n) | O(1) | [src/interview_prep/linkedlist/reverse_list.py](src/interview_prep/linkedlist/reverse_list.py) |
| 10 | Linked List Cycle | Linked list (fast and slow pointers) | O(n) | O(1) | [src/interview_prep/linkedlist/linked_list_cycle.py](src/interview_prep/linkedlist/linked_list_cycle.py) |
| 11 | Binary Tree Level Order Traversal | Tree (BFS) | O(n) | O(w) | [src/interview_prep/trees/level_order_traversal.py](src/interview_prep/trees/level_order_traversal.py) |
| 12 | Validate Binary Search Tree | Tree (DFS with bounds) | O(n) | O(h) | [src/interview_prep/trees/validate_bst.py](src/interview_prep/trees/validate_bst.py) |
| 13 | Number of Islands | Graph (DFS on a grid) | O(R * C) | O(R * C) | [src/interview_prep/graphs/number_of_islands.py](src/interview_prep/graphs/number_of_islands.py) |
| 14 | Top K Frequent Elements | Heap | O(n log k) | O(n) | [src/interview_prep/heap/top_k_frequent.py](src/interview_prep/heap/top_k_frequent.py) |
| 15 | Coin Change | Dynamic programming | O(amount * coins) | O(amount) | [src/interview_prep/dp/coin_change.py](src/interview_prep/dp/coin_change.py) |

## Run the checks

```bash
python -m ruff check . && python -m ruff format --check .   # lint and formatting
python -m mypy                          # strict type check of src and tests
python -m pytest                        # full test suite
```

## How I practice

1. Read the statement, then close the solution and re-solve it from scratch.
2. Timebox to 25 minutes. If I am stuck at 25, I read the idea (not the code) and try again.
3. Explain the approach out loud as if to an interviewer: brute force first, then the optimization, then time and space.
4. Write the edge cases (empty, single element, duplicates, negatives) before declaring it done.

Solutions drafted with Claude Code as a starting point; I re-solve them myself as practice.

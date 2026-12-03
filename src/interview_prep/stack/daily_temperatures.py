"""Daily Temperatures. Similar to LeetCode #739.

For each day, report how many days you must wait until a strictly warmer day.
If no warmer day ever comes, the answer for that day is 0.

Idea: monotonic stack of indices with decreasing temperatures. When a warmer day
arrives, pop every colder day from the stack and fill in their waiting time.

Time O(n), space O(n).
"""


def daily_temperatures(temps: list[int]) -> list[int]:
    answer = [0] * len(temps)
    pending: list[int] = []
    for i, t in enumerate(temps):
        while pending and temps[pending[-1]] < t:
            colder = pending.pop()
            answer[colder] = i - colder
        pending.append(i)
    return answer

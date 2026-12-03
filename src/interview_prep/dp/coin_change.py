"""Coin Change. Similar to LeetCode #322.

Given coin denominations (unlimited supply of each) and an amount, return the
fewest coins that sum exactly to the amount, or -1 if it cannot be done.

Idea: bottom up DP. best[a] is the fewest coins for amount a, built from
best[a - coin] + 1 over every coin. Greedy fails here (coins 1, 3, 4 and amount 6).

Time O(amount * coins), space O(amount).
"""


def min_coins(coins: list[int], amount: int) -> int:
    if amount < 0:
        return -1
    unreachable = amount + 1
    best = [unreachable] * (amount + 1)
    best[0] = 0
    for a in range(1, amount + 1):
        for coin in coins:
            if 0 < coin <= a:
                best[a] = min(best[a], best[a - coin] + 1)
    return -1 if best[amount] == unreachable else best[amount]

# Dynamic Programming in Python, Part 2
# Code & Curious
#
# Six problems, one question: where did my last move come from?
# Each table is filled from the smallest case up, so every answer
# is built from smaller answers we already have.
# Run this file to see the answers from the video.


# Problem 1: climb the stairs taking 1, 2 or 3 steps at a time *recursion version", DP versions are below
def climb(n):
    if n == 1:
        return 1
    if n == 2:
        return 2
    if n == 3:
        return 4
    return climb(n - 1) + climb(n - 2) + climb(n - 3)


# Problem 2: climb with any list of jumps
def count_ways(n, jumps):
    ways = [0] * (n + 1)
    ways[0] = 1   # the ground
    for step in range(1, n + 1):
        for jump in jumps:
            if step - jump >= 0:
                ways[step] += ways[step - jump]
    return ways[n]


# Problem 3: cheapest way up when every step charges a toll
# cost[0] is the ground, which is free
cost = [0, 3, 2, 4, 1, 5]

def min_cost(cost):
    best = [0] * len(cost)
    best[1] = cost[1]
    for i in range(2, len(cost)):
        best[i] = cost[i] + min(best[i - 1], best[i - 2])
    return best[-1]


# Problem 4: house robber, never two houses side by side
# money[0] stands for "no houses yet"
money = [0, 2, 7, 9, 3, 1]

def rob(money):
    best = [0] * len(money)
    best[1] = money[1]
    for i in range(2, len(money)):
        best[i] = max(best[i - 1], money[i] + best[i - 2])
    return best[-1]


# Problem 5: rod cutting, the most money from a rod of length n
# price[k] is what a piece of length k sells for
price = [0, 1, 5, 8, 9]

def cut_rod(n):
    best = [0] * (n + 1)
    for i in range(1, n + 1):
        for k in range(1, i + 1):   # k is the length of the last piece
            best[i] = max(best[i], price[k] + best[i - k])
    return best[n]


# Problem 6: coin change, the fewest coins that make an amount
coins = [1, 3, 4]

def fewest(amount):
    best = [0] + [float("inf")] * amount   # infinity: not reachable yet
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                # pay with coin c: what is left takes best[a - c] coins, plus this one
                best[a] = min(best[a], best[a - c] + 1)
    return best[amount]


# The same ideas written the other two ways, as shown in the video

# memoization: save each answer in a notebook (a dictionary), look there first
memo = {}

def climb_memo(n):
    if n == 1:
        return 1
    if n == 2:
        return 2
    if n == 3:
        return 4
    if n in memo:
        return memo[n]
    memo[n] = climb_memo(n - 1) + climb_memo(n - 2) + climb_memo(n - 3)
    return memo[n]


# tabulation: fill a table from the bottom up, no function calls itself
def climb_table(n):
    ways = [0] * (n + 1)
    ways[0] = 1   # the ground
    for step in range(1, n + 1):
        for jump in (1, 2, 3):
            if step - jump >= 0:
                ways[step] += ways[step - jump]
    return ways[n]


# coin change with memoization
coin_memo = {0: 0}

def fewest_memo(amount):
    if amount in coin_memo:
        return coin_memo[amount]
    best = float("inf")
    for c in coins:
        if c <= amount:
            best = min(best, fewest_memo(amount - c) + 1)
    coin_memo[amount] = best
    return best


if __name__ == "__main__":
    print("climb(5), steps of 1, 2 or 3:", climb(5))              # 13
    print("count_ways(5, [1, 2]):", count_ways(5, [1, 2]))        # 8
    print("count_ways(5, [1, 2, 3]):", count_ways(5, [1, 2, 3]))  # 13
    print("count_ways(7, [1, 3, 5]):", count_ways(7, [1, 3, 5]))  # 12
    print("min_cost(cost):", min_cost(cost))                      # 8
    print("rob(money):", rob(money))                              # 12
    print("cut_rod(4):", cut_rod(4))                              # 10
    print("fewest(6):", fewest(6))                                # 2
    print("climb_memo(6):", climb_memo(6))                        # 24
    print("climb_table(6):", climb_table(6))                      # 24
    print("fewest_memo(6):", fewest_memo(6))                      # 2

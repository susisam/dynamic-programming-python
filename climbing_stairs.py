# Climbing Stairs (LeetCode 70)
# You can take 1 or 2 steps at a time.
# How many different ways are there to reach step n?


# 1. Plain recursion: correct, but repeats the same work
def climb_recursive(n):
    if n <= 2:
        return n
    return climb_recursive(n - 1) + climb_recursive(n - 2)


# 2. Memoization (top down): remember every answer
def climb_memo(n, memo=None):
    if memo is None:
        memo = {}
    if n <= 2:
        return n
    if n not in memo:
        memo[n] = climb_memo(n - 1, memo) + climb_memo(n - 2, memo)
    return memo[n]


# 3. Tabulation (bottom up): fill a table from the smallest step
def climb_table(n):
    if n <= 2:
        return n
    # index 0 is not used: there is no step 0, steps start from 1
    ways = [0] * (n + 1)
    ways[1] = 1
    ways[2] = 2
    for step in range(3, n + 1):
        ways[step] = ways[step - 1] + ways[step - 2]
    return ways[n]


# 4. Optimised tabulation: keep only the last two answers
def climb_stairs(n):
    if n <= 2:
        return n
    two_back, one_back = 1, 2
    for _ in range(3, n + 1):
        two_back, one_back = one_back, two_back + one_back
    return one_back


if __name__ == "__main__":
    for n in (1, 2, 3, 4, 5, 10, 45):
        print(n, climb_stairs(n))

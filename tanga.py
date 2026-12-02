def tanga(coins, amount):
    inf = amount + 1
    dp = [inf] * (amount + 1)
    dp[0] = 0

    for s in range(1, amount + 1):
        for coin in coins:
            if coin <= s:
                dp[s] = min(dp[s], dp[s - coin] + 1)

    return -1 if dp[amount] == inf else dp[amount]

print(tanga([1, 5, 6, 9], 11))  # Output: 2 (11 = 6 + 5)
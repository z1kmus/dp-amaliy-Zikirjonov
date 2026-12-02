def zinapoya(n):
    if n <= 1:
        return 1
    else:
        return zinapoya(n - 1) + zinapoya(n - 2)

print(zinapoya(10))  # Example usage, should return 89
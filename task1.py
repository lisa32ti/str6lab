def knapsack_table(items, cap):
    n = len(items)
    dp = [[0] * (cap + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        name, wi, vi = items[i - 1]
        for w in range(cap + 1):
            dp[i][w] = dp[i - 1][w]
            if wi <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - wi] + vi)

    header = "i\\w |" + "".join(f"{w:4}" for w in range(cap + 1))
    print(header)
    print("-" * len(header))
    for i in range(n + 1):
        print(f"{i:3} |" + "".join(f"{dp[i][w]:4}" for w in range(cap + 1)))

    chosen, w = [], cap
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            name, wi, vi = items[i - 1]
            chosen.append((name, wi, vi))
            w -= wi
    chosen.reverse()

    print("\nМаксимальная ценность:", dp[n][cap])
    print("Оптимальный набор:")
    tw = tv = 0
    for name, wi, vi in chosen:
        print(f"  {name}: вес {wi}, ценность {vi}")
        tw += wi; tv += vi
    print(f"  Итого: вес {tw}, ценность {tv}")


items_v4 = [
    ("вода",   2, 6),
    ("книга",  1, 3),
    ("еда",    4, 9),
    ("куртка", 1, 5),
    ("камера", 3, 6),
]
knapsack_table(items_v4, 6)
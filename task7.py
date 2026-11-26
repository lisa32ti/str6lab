def greedy_atm(n, coins=(100, 50, 10, 4, 3, 1)):
    result = []
    for c in coins:
        while n >= c:
            result.append(c); n -= c
    return result, len(result)

def dp_atm(n, coins=(1, 3, 4, 10, 50, 100)):
    INF = 10**9
    dp = [INF]*(n+1); prev = [-1]*(n+1); dp[0] = 0
    for s in range(1, n+1):
        for c in coins:
            if c <= s and dp[s-c]+1 < dp[s]:
                dp[s] = dp[s-c]+1; prev[s] = c
    if dp[n] == INF: return None, -1
    res, s = [], n
    while s > 0:
        c = prev[s]; res.append(c); s -= c
    res.sort(reverse=True)
    return res, dp[n]

if __name__ == '__main__':
    print('Контрпример: n=6')
    g, gc = greedy_atm(6); d, dc = dp_atm(6)
    print(f'Жадный: {g} ({gc} монет)')
    print(f'ДП:     {d} ({dc} монет)')

    print('\nСравнение на разных суммах')
    for n in (6, 8, 9, 12, 13, 27):
        g, gc = greedy_atm(n); d, dc = dp_atm(n)
        print(f'n={n:3d}: жадный={g} ({gc}), ДП={d} ({dc})')

    print('\nИнтерактивный ввод')
    n = int(input('Сумма: '))
    print('Жадный:', greedy_atm(n))
    print('ДП:    ', dp_atm(n))
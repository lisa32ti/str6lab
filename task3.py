def lcsubstr_table(a, b):
    n, m = len(a), len(b)
    dp = [[0]*(m+1) for _ in range(n+1)]
    best = 0
    end_a = end_b = 0

    for i in range(1, n+1):
        for j in range(1, m+1):
            if a[i-1] == b[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
                if dp[i][j] > best:
                    best = dp[i][j]
                    end_a, end_b = i, j
            else:
                dp[i][j] = 0
    return dp, best, end_a, end_b


def print_table(a, b, dp):
    header = ['   '] + ['—'] + [f'{ch}({j})' for j, ch in enumerate(b)]
    print('\t'.join(header))
    for i in range(len(a)+1):
        if i == 0:
            row = ['—'] + [str(x) for x in dp[0]]
        else:
            row = [f'{a[i-1]}({i-1})'] + [str(x) for x in dp[i]]
        print('\t'.join(row))


if __name__ == '__main__':
    a = 'blue'
    b = 'clue'

    dp, best, ea, eb = lcsubstr_table(a, b)
    print(f'Строки: a = {a!r}, b = {b!r}\n')
    print_table(a, b, dp)

    substr = a[ea-best:ea]
    print(f'\nМаксимальная длина общей подстроки: {best}')
    print(f'Подстрока: {substr!r}')
    print(f'В {a!r}: позиции {ea-best}..{ea-1}; в {b!r}: позиции {eb-best}..{eb-1}')
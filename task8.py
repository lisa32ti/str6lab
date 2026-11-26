from functools import lru_cache
from copy import deepcopy

DENOMS = (100, 50, 10, 4, 3, 1)

def best_withdrawal(n, stock):
    coins = [c for c in DENOMS if stock.get(c, 0) > 0]

    @lru_cache(maxsize=None)
    def solve(s, idx):
        if s == 0:
            return ()
        if idx == len(coins):
            return None
        c = coins[idx]
        maxk = min(stock[c], s // c)
        best = None
        for k in range(maxk, -1, -1):
            rest = solve(s - k * c, idx + 1)
            if rest is not None:
                cand = (c,) * k + rest
                if best is None or len(cand) < len(best):
                    best = cand
        return best

    res = solve(n, 0)
    solve.cache_clear()
    if res is None:
        return None, -1
    return list(res), len(res)


def apply_withdrawal(stock, res):
    for c in res:
        stock[c] -= 1


def print_stock(stock):
    parts = [f'{c}р: {stock[c]}' for c in DENOMS if stock.get(c, 0) > 0]
    print('  Остаток в банкомате: ' + (', '.join(parts) if parts else 'пусто'))


def run(clients, stock):
    print('Начальный запас:')
    print_stock(stock)
    print()
    for i, n in enumerate(clients, 1):
        print(f'Клиент {i}: хочет снять {n} руб.')
        res, cnt = best_withdrawal(n, stock)
        if res is None:
            print('  Невозможно выдать: не хватает купюр/монет.')
        else:
            print(f'  Выдано: {res}  (всего {cnt} шт.)')
            apply_withdrawal(stock, res)
            print_stock(stock)
        print()


if __name__ == '__main__':
    print('ЗАПУСК 1: достаточно запасов')
    stock1 = {100: 1, 50: 2, 10: 5, 4: 10, 3: 10, 1: 20}
    run([126, 77, 13], stock1)

    print('ЗАПУСК 2: запас ограничен, часть запросов не проходит')
    stock2 = {100: 0, 50: 1, 10: 2, 4: 1, 3: 1, 1: 3}
    run([77, 60, 10], stock2)

    print('ЗАПУСК 3: банкомат почти пуст')
    stock3 = {100: 0, 50: 0, 10: 0, 4: 0, 3: 0, 1: 2}
    run([5, 2], stock3)
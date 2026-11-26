import random

EPS = 1e-9

def first_fit(items):
    """1. Первый подходящий ящик (First Fit)."""
    boxes = []
    for x in items:
        placed = False
        for b in boxes:
            if sum(b) + x <= 1.0 + EPS:
                b.append(x)
                placed = True
                break
        if not placed:
            boxes.append([x])
    return boxes

def best_fit(items):
    """2. Наиболее подходящий ящик (Best Fit): минимум свободного места после укладки."""
    boxes = []
    for x in items:
        best_idx, best_rem = -1, 2.0
        for i, b in enumerate(boxes):
            rem = 1.0 - sum(b)
            if rem + EPS >= x and rem < best_rem:
                best_rem, best_idx = rem, i
        if best_idx == -1:
            boxes.append([x])
        else:
            boxes[best_idx].append(x)
    return boxes

def next_fit(items):
    """3. Следующий подходящий ящик (Next Fit): не возвращаемся к старым ящикам."""
    boxes = []
    cur = []
    for x in items:
        if sum(cur) + x <= 1.0 + EPS:
            cur.append(x)
        else:
            if cur:
                boxes.append(cur)
            cur = [x]
    if cur:
        boxes.append(cur)
    return boxes

def worst_fit(items):
    """4. Наименее подходящий ящик (Worst Fit): максимум свободного места после укладки."""
    boxes = []
    for x in items:
        worst_idx, worst_rem = -1, -1.0
        for i, b in enumerate(boxes):
            rem = 1.0 - sum(b)
            if rem + EPS >= x and rem > worst_rem:
                worst_rem, worst_idx = rem, i
        if worst_idx == -1:
            boxes.append([x])
        else:
            boxes[worst_idx].append(x)
    return boxes

STRATEGIES = [
    ('First Fit',  first_fit),
    ('Best Fit',   best_fit),
    ('Next Fit',   next_fit),
    ('Worst Fit',  worst_fit),
]

def show(name, boxes):
    print(f'{name}: {len(boxes)} ящиков')
    for i, b in enumerate(boxes, 1):
        print(f'  ящик {i}: {b}  (сумма {sum(b):.2f})')

if __name__ == '__main__':
    demo = [0.5, 0.7, 0.3, 0.9, 0.6, 0.8, 0.1, 0.4, 0.2, 0.5]
    print('Пример из задания')
    for name, f in STRATEGIES:
        show(name, f(demo))
    print()

    random.seed(42)
    print('Случайные наборы')
    for n in (50, 100, 200, 500):
        items = [round(random.uniform(0.1, 0.9), 2) for _ in range(n)]
        counts = {name: len(f(items)) for name, f in STRATEGIES}
        lower = -(-sum(items) // 1.0) 
        print(f'n={n:3d}  нижняя оценка={int(lower):3d}  ' +
              '  '.join(f'{k}={v}' for k, v in counts.items()))
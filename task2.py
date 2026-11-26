import time, random
import matplotlib.pyplot as plt

items = [(2,6),(1,3),(4,9),(1,5),(3,6)]
names = ["вода","книга","еда","куртка","камера"]
cap = 6

def brute(items, cap):                       # O(2^n)
    best, bs = 0, []
    for m in range(1 << len(items)):
        w = v = 0; cur = []
        for i in range(len(items)):
            if m & (1 << i):
                w += items[i][0]; v += items[i][1]; cur.append(i)
        if w <= cap and v > best:
            best, bs = v, cur
    return best, bs

def greedy(items, cap):                      # O(n log n)
    idx = sorted(range(len(items)), key=lambda i: items[i][1]/items[i][0], reverse=True)
    w = v = 0; ch = []
    for i in idx:
        if w + items[i][0] <= cap:
            w += items[i][0]; v += items[i][1]; ch.append(i)
    return v, ch

def dp(items, cap):                          # O(n*W)
    n = len(items)
    d = [[0]*(cap+1) for _ in range(n+1)]
    for i in range(1, n+1):
        wi, vi = items[i-1]
        for w in range(cap+1):
            d[i][w] = d[i-1][w]
            if wi <= w:
                d[i][w] = max(d[i][w], d[i-1][w-wi] + vi)
    w, ch = cap, []
    for i in range(n, 0, -1):
        if d[i][w] != d[i-1][w]:
            ch.append(i-1); w -= items[i-1][0]
    return d[n][cap], ch[::-1]

def show(l, v, idx): print(f"{l}: {v}, {[names[i] for i in idx]}")

print("Вариант 4, cap=6")
show("Brute ", *brute(items, cap))
show("Greedy", *greedy(items, cap))
show("DP    ", *dp(items, cap))

print("\nКонтрпример жадного")
bad = [(10,60),(20,100),(30,120)]
show("Greedy", *greedy(bad, 50))
show("DP    ", *dp(bad, 50))

ns = list(range(5, 18))
tb, tg, td = [], [], []
for n in ns:
    it = [(random.randint(1,10), random.randint(1,20)) for _ in range(n)]
    c = n*3
    t = time.perf_counter(); brute(it, c); tb.append(time.perf_counter()-t)
    t = time.perf_counter(); greedy(it, c); tg.append(time.perf_counter()-t)
    t = time.perf_counter(); dp(it, c); td.append(time.perf_counter()-t)

plt.plot(ns, tb, label="brute O(2^n)")
plt.plot(ns, tg, label="greedy O(n log n)")
plt.plot(ns, td, label="DP O(n*W)")
plt.xlabel("n"); plt.ylabel("time"); plt.legend(); plt.grid(); plt.show()
def longest_common_substring_len(a, b):
    n, m = len(a), len(b)
    dp = [[0]*(m+1) for _ in range(n+1)]
    best = 0
    for i in range(1, n+1):
        for j in range(1, m+1):
            if a[i-1] == b[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
                if dp[i][j] > best:
                    best = dp[i][j]
            else:
                dp[i][j] = 0
    return best

def most_similar_substring(word, candidates):
    best_word, best_len = None, -1
    for c in candidates:
        L = longest_common_substring_len(word, c)
        if L > best_len:
            best_len, best_word = L, c
    return best_word, best_len

if __name__ == "__main__":
    word = input("Слово с ошибкой: ").strip()
    candidates = input("Похожие слова через пробел: ").split()
    w, L = most_similar_substring(word, candidates)
    print(f"Самое похожее слово: {w} (длина общей подстроки = {L})")
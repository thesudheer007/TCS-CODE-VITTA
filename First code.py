def min_operations(shuffled, original):
    n = len(shuffled)
    # DP for LCS
    dp = [[0] * (n+1) for _ in range(n+1)]
    for i in range(n):
        for j in range(n):
            if shuffled[i] == original[j]:
                dp[i+1][j+1] = dp[i][j] + 1
            else:
                dp[i+1][j+1] = max(dp[i][j+1], dp[i+1][j])
    lcs_len = dp[n][n]
    return n - lcs_len

# Input handling
N = int(input().strip())
input()  # "shuffled"
shuffled = [input().strip() for _ in range(N)]
input()  # "original"
original = [input().strip() for _ in range(N)]

print(min_operations(shuffled, original))
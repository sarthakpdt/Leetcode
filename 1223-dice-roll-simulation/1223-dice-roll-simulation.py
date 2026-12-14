class Solution(object):
    def dieSimulator(self, n, rollMax):
        M = 10**9 + 7
        dp = [[0] * 6 for _ in range(n + 1)]
        tot = [0] * (n + 1)
        tot[0] = 1
        for i in range(1, n + 1):
            for j in range(6):
                dp[i][j] = tot[i - 1]
                k = i - rollMax[j] - 1
                if k >= 0:
                    dp[i][j] -= tot[k] - dp[k][j]
                dp[i][j] %= M
            tot[i] = sum(dp[i]) % M
        return tot[n]
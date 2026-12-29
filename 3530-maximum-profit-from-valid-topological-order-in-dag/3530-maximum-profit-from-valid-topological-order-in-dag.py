import numpy as np
class Solution(object):
    def maxProfit(self, n, edges, score):
        pm = [0] * n
        for u, v in edges:
            pm[v] |= 1 << u
        N = 1 << n
        NEG = -(10 ** 15)
        dp = np.full(N, NEG, dtype=np.int64)
        dp[0] = 0
        pc = np.zeros(N, dtype=np.int8)
        for i in range(n):
            pc[1 << i:1 << (i + 1)] = pc[:1 << i] + 1
        order = np.argsort(pc, kind='mergesort')
        counts = np.bincount(pc, minlength=n + 1)
        start = int(counts[0])
        for c in range(1, n + 1):
            cnt = int(counts[c])
            ms = order[start:start + cnt]
            start += cnt
            for i in range(n):
                sel = ms[(((ms >> i) & 1) == 1) & ((ms & pm[i]) == pm[i])]
                if sel.size == 0:
                    continue
                cand = dp[sel ^ (1 << i)] + score[i] * c
                dp[sel] = np.maximum(dp[sel], cand)
        return int(dp[N - 1])
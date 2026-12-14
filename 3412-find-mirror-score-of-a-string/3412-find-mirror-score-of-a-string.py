class Solution(object):
    def calculateScore(self, s):
        pos = [[] for _ in range(26)]
        ans = 0
        for i, c in enumerate(s):
            x = ord(c) - 97
            m = 25 - x
            if pos[m]:
                ans += i - pos[m].pop()
            else:
                pos[x].append(i)
        return ans
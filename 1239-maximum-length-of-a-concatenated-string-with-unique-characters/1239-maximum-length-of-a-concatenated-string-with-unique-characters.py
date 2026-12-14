class Solution(object):
    def maxLength(self, arr):
        dp=[set()]
        for s in arr:
            if len(set(s))<len(s):
                continue
            s=set(s)
            for c in dp[:]:
                if not (c&s):
                    dp.append(c|s)
        return max(len(c) for c in dp)
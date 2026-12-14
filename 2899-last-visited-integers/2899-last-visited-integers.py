class Solution(object):
    def lastVisitedIntegers(self, nums):
        seen = []
        ans = []
        k = 0
        for x in nums:
            if x > 0:
                seen.append(x)
                k = 0
            else:
                k += 1
                ans.append(seen[-k] if k <= len(seen) else -1)
        return ans
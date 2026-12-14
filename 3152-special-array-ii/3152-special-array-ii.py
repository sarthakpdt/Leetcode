class Solution(object):
    def isArraySpecial(self, nums, queries):
        n = len(nums)
        pref = [0] * n
        for i in range(1, n):
            pref[i] = pref[i - 1] + (nums[i] % 2 == nums[i - 1] % 2)
        return [pref[r] == pref[l] for l, r in queries]
class Solution(object):
    def maxProduct(self, nums):
        nums.sort()
        return max(abs(nums[-1]*nums[-2]), abs(nums[0]*nums[1]), abs(nums[0]*nums[-1]))*100000
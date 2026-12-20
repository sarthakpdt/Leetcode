class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)
        total=0
        for i in range(n):
            minn=nums[i]
            maxx=nums[i]
            for j in range(i+1,n):
                minn=min(minn,nums[j])
                maxx=max(maxx,nums[j])
                total+=maxx-minn
        return total
        
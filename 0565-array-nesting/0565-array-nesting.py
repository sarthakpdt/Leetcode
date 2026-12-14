class Solution(object):
    def arrayNesting(self, nums):
        ans=0
        for i in range(len(nums)):
            if nums[i]!=-1:
                c=0
                while nums[i]!=-1:
                    nums[i],i=-1,nums[i]
                    c+=1
                ans=max(ans,c)
        return ans
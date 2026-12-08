class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        lst=[]
        n=len(nums)
        total=sum(nums)
        cur=0
        for i in range(n):
            cur+=nums[i]
            left=cur//(i+1)
            right=(total-cur)//(n-i-1) if (n-i-1) else 0
            diff=abs(left-right)
            lst.append(diff)
        return lst.index(min(lst))
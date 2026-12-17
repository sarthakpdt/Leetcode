class Solution(object):
    def longestArithmetic(self,nums):
        n=len(nums)
        if n<=2:
            return n
        left=[1]*n
        right=[1]*n
        for i in range(1,n):
            if i>=2 and nums[i]-nums[i-1]==nums[i-1]-nums[i-2]:
                left[i]=left[i-1]+1
            else:
                left[i]=2
        for i in range(n-2,-1,-1):
            if i+2<n and nums[i+1]-nums[i]==nums[i+2]-nums[i+1]:
                right[i]=right[i+1]+1
            else:
                right[i]=2
        ans=min(n,max(max(left),max(right))+1)
        for i in range(1,n-1):
            d=nums[i+1]-nums[i-1]
            if d%2==0:
                diff=d//2
                l=left[i-1] if i>=2 and nums[i-1]-nums[i-2]==diff else 1
                r=right[i+1] if i+2<n and nums[i+2]-nums[i+1]==diff else 1
                ans=max(ans,l+r+1)
        return ans
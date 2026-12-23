class Solution(object):
    def appealSum(self, s):
        n=len(s)
        last=[-1]*26
        curr=0
        ans=0
        for i in range(n):
            idx=ord(s[i])-ord('a')
            curr+=i-last[idx]
            ans+=curr
            last[idx]=i
        return ans
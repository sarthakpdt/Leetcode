class Solution(object):
    def findValidSplit(self,nums):
        n=len(nums)
        first={}
        last={}
        def get_factors(x):
            res=[]
            d=2
            while d*d<=x:
                if x%d==0:
                    res.append(d)
                    while x%d==0:
                        x//=d
                d+=1
            if x>1:
                res.append(x)
            return res
        for i,x in enumerate(nums):
            for p in get_factors(x):
                if p not in first:
                    first[p]=i
                last[p]=i
        diff=[0]*(n+1)
        for p in first:
            diff[first[p]]+=1
            diff[last[p]]-=1
        cur=0
        for i in range(n-1):
            cur+=diff[i]
            if cur==0:
                return i
        return -1
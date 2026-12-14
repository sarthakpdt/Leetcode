class Solution(object):
    def maxValue(self,nums,k):
        n=len(nums)
        def get_dp(arr):
            dp=[set() for _ in range(k+1)]
            dp[0].add(0)
            res=[]
            for x in arr:
                for j in range(k-1,-1,-1):
                    if dp[j]:
                        nxt={v|x for v in dp[j]}
                        dp[j+1].update(nxt)
                res.append(dp[k].copy())
            return res
        left=get_dp(nums)
        right=get_dp(nums[::-1])[::-1]
        ans=0
        for i in range(k-1,n-k):
            l_set=left[i]
            r_set=right[i+1]
            for a in l_set:
                for b in r_set:
                    if (a^b)>ans:
                        ans=a^b
        return ans
from collections import Counter
class Solution(object):
    def minOperations(self,nums):
        ans=0
        for v in Counter(nums).values():
            if v==1:
                return -1
            ans+=(v+2)//3
        return ans
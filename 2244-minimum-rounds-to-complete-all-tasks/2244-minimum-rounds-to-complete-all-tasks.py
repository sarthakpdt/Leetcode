from collections import Counter

class Solution(object):
    def minimumRounds(self,tasks):
        ans=0
        for v in Counter(tasks).values():
            if v==1:
                return -1
            ans+=(v+2)//3
        return ans
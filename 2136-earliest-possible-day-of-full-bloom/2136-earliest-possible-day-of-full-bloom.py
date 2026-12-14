class Solution(object):
    def earliestFullBloom(self, plantTime, growTime):
        cur=ans=0
        for g,p in sorted(zip(growTime,plantTime), reverse=True):
            cur+=p
            ans=max(ans,cur+g)
        return ans
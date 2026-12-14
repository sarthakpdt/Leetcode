class Solution(object):
    def numPairsDivisibleBy60(self, time):
        c=[0]*60
        ans=0
        for t in time:
            ans+=c[-t%60]
            c[t%60]+=1
        return ans
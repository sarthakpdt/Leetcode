class Solution(object):
    def maxBottlesDrunk(self,numBottles,numExchange):
        ans=numBottles
        empty=numBottles
        while empty>=numExchange:
            empty-=numExchange
            empty+=1
            numExchange+=1
            ans+=1
        return ans
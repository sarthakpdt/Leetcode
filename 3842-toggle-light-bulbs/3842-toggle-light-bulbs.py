class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        dic={}
        for i in bulbs:
            if i in dic:
                dic[i]+=1
            else:
                dic[i]=1
        ans=[i for i in dic if dic[i]%2==1]
        return sorted(ans)
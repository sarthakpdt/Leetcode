class Solution(object):
    def kthDistinct(self, arr, k):
        dic={}
        for i in arr:
            dic[i]=dic.get(i,0)+1
        for i in arr:
            if (dic[i]==1):
                k-=1
                if (k==0):
                    return i
        return ""
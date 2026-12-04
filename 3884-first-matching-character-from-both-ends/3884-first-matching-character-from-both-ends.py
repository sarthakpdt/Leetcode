class Solution(object):
    def firstMatchingIndex(self,s):
        n=len(s)
        i=0
        while (i<(n//2+1)):
            if (s[i]==s[n-i-1]):
                return i
            i+=1
        return -1
class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        i=0
        n=len(s)
        for word in words:
            for ch in word:
                if i<n and ch==s[i]:
                    i+=1
                else:
                    return False
            if i==n:
                return True
        return False
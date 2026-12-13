class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        s=list(s)
        i=0
        while (i<len(s)):
            if (s[i].isalpha()):
                i+=1
            elif (s[i].isdigit()):
                s[i]=chr(ord(s[i-1])+int(s[i]))
                i+=1
        return "".join(s)
        
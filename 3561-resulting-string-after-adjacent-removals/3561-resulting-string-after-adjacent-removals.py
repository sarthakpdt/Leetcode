class Solution(object):
    def resultingString(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack=[]
        for i in range(len(s)):
            if (stack):
                a=ord(stack[-1])
                b=ord(s[i])
                if (abs(a-b)==1 or abs(a-b)==25):
                    stack.pop()
                else:
                    stack.append(s[i])
            else:
                stack.append(s[i])
        return "".join(stack)
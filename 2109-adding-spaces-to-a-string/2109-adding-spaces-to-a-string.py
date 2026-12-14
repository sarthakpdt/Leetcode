class Solution(object):
    def addSpaces(self, s, spaces):
        res = []
        p = 0
        for i in spaces:
            res.append(s[p:i])
            p = i
        res.append(s[p:])
        return ' '.join(res)
class Solution(object):
    def secondHighest(self,s):
        arr=set()
        for i in s:
            if i.isdigit():
                arr.add(int(i))
        arr=sorted(arr)
        if len(arr)<2:
            return -1
        return arr[-2]
class Solution(object):
    def maximumNumber(self, num, change):
        a=list(num)
        m=False
        for i in range(len(a)):
            d=int(a[i])
            if change[d]>d:
                a[i]=str(change[d])
                m=True
            elif change[d]<d and m:
                break
        return ''.join(a)
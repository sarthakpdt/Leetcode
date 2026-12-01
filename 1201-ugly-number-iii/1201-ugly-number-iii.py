class Solution(object):
    def nthUglyNumber(self, n, a, b, c):
        """
        :type n: int
        :type a: int
        :type b: int
        :type c: int
        :rtype: int
        """
        def lcm(x,y):
            return (x*y)//gcd(x,y)
        def gcd(x,y):
            while (y!=0):
                x,y=y,x%y
            return x
        ab=lcm(a,b)
        bc=lcm(b,c)
        ac=lcm(a,c)
        abc=lcm(ab,c)
        left=1
        right=2000000000
        while (left<right):
            mid=(left+right)//2
            count=mid//a+mid//b+mid//c-mid//ab-mid//bc-mid//ac+mid//abc
            if (count>=n):
                right=mid
            else:
                left=mid+1
        return left 
        
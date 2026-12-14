class Solution(object):

    def hasSameDigits(self, s):
        n = len(s) - 2
        a = list(map(int, s))
        c2_mod5 = [[1,0,0,0,0],[1,1,0,0,0],[1,2,1,0,0],[1,3,3,1,0],[1,4,6,4,1]]
        
        def ncr_mod10(n, k):
            m2 = 1 if (n & k) == k else 0
            m5 = 1
            tn, tk = n, k
            while tn or tk:
                m5 = (m5 * c2_mod5[tn % 5][tk % 5]) % 5
                tn //= 5
                tk //= 5
            return (5 * m2 + 6 * m5) % 10

        d1 = d2 = 0
        for i in range(n + 1):
            c = ncr_mod10(n, i)
            d1 = (d1 + c * a[i]) % 10
            d2 = (d2 + c * a[i + 1]) % 10
        return d1 == d2
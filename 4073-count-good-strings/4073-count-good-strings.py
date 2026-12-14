class Solution(object):
    def countGoodStrings(self, n):
        M = 10**9 + 7
        def fib(n):
            if n == 0:
                return (0, 1)
            a, b = fib(n >> 1)
            c = a * ((b << 1) - a) % M
            d = (a * a + b * b) % M
            return (d, (c + d) % M) if n & 1 else (c, d)
        return (fib(n)[0] * 2) % M
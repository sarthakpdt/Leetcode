class Solution(object):

    def countValidSubstrings(self, s):
        last_a = -1
        last_ab = -1
        ans = 0
        for i, c in enumerate(s):
            if c == 'a':
                last_a = i
            elif c == 'b':
                if last_a > last_ab:
                    last_ab = last_a
            else:
                pass
        last_a = -1
        last_ab = -1
        bad = -1
        ans = 0
        for i, c in enumerate(s):
            if c == 'a':
                last_a = i
            elif c == 'b':
                last_ab = max(last_ab, last_a)
            else:
                bad = max(bad, last_ab)
            ans += i - bad
        return ans
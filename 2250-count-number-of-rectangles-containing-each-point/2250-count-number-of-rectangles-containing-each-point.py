from bisect import bisect_left
class Solution(object):
    def countRectangles(self, rectangles, points):
        b = [[] for _ in range(101)]
        for l, h in rectangles:
            b[h].append(l)
        for row in b:
            row.sort()
        return [
            sum(len(b[h]) - bisect_left(b[h], x) for h in range(y, 101) if b[h])
            for x, y in points
        ]
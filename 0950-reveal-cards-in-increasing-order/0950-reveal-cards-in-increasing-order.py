from collections import deque
class Solution(object):
    def deckRevealedIncreasing(self, deck):
        d = deque()
        for x in sorted(deck, reverse=True):
            if d:
                d.appendleft(d.pop())
            d.appendleft(x)
        return list(d)
from bisect import bisect_left, bisect_right
class ExamTracker(object):
    def __init__(self):
        self.t = []
        self.p = [0]
    def record(self, time, score):
        self.t.append(time)
        self.p.append(self.p[-1] + score)
    def totalScore(self, startTime, endTime):
        l = bisect_left(self.t, startTime)
        r = bisect_right(self.t, endTime)
        return self.p[r] - self.p[l]
"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if not len(intervals):
            return True
        intervals = sorted(intervals, key=lambda x: x.start)
        prevInterval = intervals[0]
        for i in range(1, len(intervals)):
            if prevInterval.end > intervals[i].start:
                return False
            else:
                prevInterval = intervals[i]
        return True
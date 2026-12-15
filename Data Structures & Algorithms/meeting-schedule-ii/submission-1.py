"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not len(intervals):
            return 0
        tmp = []
        for i in intervals:
            tmp.append([i.start, 1])
            tmp.append([i.end, -1])
    
        tmp = sorted(tmp, key=lambda x: (x[0],x[1]))
        roomsOccupied, maxResult = 0, 0
        for t, val in tmp:
            roomsOccupied += val
            maxResult = max(roomsOccupied, maxResult)
        return maxResult
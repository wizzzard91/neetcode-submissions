class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        res = []
        intervals = sorted(intervals, key=lambda i: i[0])
        prevInterval = intervals[0]
        for i in range(1, len(intervals)):
            if prevInterval[1] >= intervals[i][0]:
                prevInterval[1] = max(prevInterval[1], intervals[i][1])
            else:
                res.append(prevInterval)
                prevInterval = intervals[i]

        res.append(prevInterval)
        return res
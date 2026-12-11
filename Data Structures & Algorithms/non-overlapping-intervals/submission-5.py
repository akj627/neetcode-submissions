class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        cnt = 0

        intervals.sort(key = lambda x : x[0])
        lastend = intervals[0][1]
        for i in range(1, len(intervals)):
            if lastend > intervals[i][0]:
                cnt += 1
                lastend = min(lastend, intervals[i][1])
            else:
                lastend = intervals[i][1]
        return cnt
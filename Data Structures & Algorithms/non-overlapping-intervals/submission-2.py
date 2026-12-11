class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        cnt = 0

        intervals.sort(key = lambda x : x[0])

        for i in range(1, len(intervals)):
            if intervals[i-1][1] > intervals[i][0]:
                cnt += 1
                intervals[i][1] = min(intervals[i-1][1], intervals[i][1])

        return cnt
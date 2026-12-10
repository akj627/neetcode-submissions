class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key = lambda x:x[0])

        res = [intervals[0]]
        cnt = 0
        for start, end in intervals[1:]:
            lastend = res[-1][1]

            if lastend > start:
                cnt += 1
                res[-1][1] = min(end, lastend)
            else:
                res.append([start, end])
        return cnt
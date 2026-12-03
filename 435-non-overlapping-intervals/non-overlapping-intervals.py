class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        if not intervals:
            return 0
        intervals.sort(key=lambda x:x[1])
        prev_end=intervals[0][1]
        cnt=0
        for i in range(1,len(intervals)):
            if intervals[i][0]<prev_end:
                cnt+=1
            else:
                prev_end=intervals[i][1]
        return cnt
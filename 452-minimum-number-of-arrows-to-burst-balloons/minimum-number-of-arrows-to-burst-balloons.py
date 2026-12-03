class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        if not points:
            return 0
        cnt=1
        points.sort(key=lambda x:x[1])
        prev_end=points[0][1]
        for i in range(1,len(points)):
            if points[i][0]>prev_end:
                prev_end=points[i][1]
                cnt+=1
        return cnt
    
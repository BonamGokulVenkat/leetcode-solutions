class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        m=len(heights)
        n=len(heights[0])
        dp=[[float("inf")]*n for _ in range(m)]
        dp[0][0]=0
        heap=[(0,0,0)]
        directions=[
            (0,1),(1,0),(0,-1),(-1,0)
        ]
        while heap:
            curr_effort,r,c=heapq.heappop(heap)
            if r==m-1 and c==n-1:
                return curr_effort
            if curr_effort>dp[r][c]:
                continue
            for dr,dc in directions:
                nr,nc=r+dr,c+dc
                if 0<=nr<m and 0<=nc<n:
                    new_effort=max(curr_effort,abs(heights[r][c]-heights[nr][nc]))
                    if new_effort<dp[nr][nc]:
                        dp[nr][nc]=new_effort
                        heapq.heappush(heap,(new_effort,nr,nc))
        return dp[m-1][n-1]
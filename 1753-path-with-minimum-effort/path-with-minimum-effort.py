class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        m=len(heights)
        n=len(heights[0])
        dp=[[float("inf")]*n for _ in range(m)]
        heap=[(0,0,0)]
        dp[0][0]=0
        directions=[
            (0,1),(1,0),(0,-1),(-1,0)
        ]
        while heap:
            effort,r,c=heapq.heappop(heap)
            if r==m-1 and c==n-1:
                return effort
            if effort>dp[r][c]:
                continue
            for dr,dc in directions:
                nr=r+dr
                nc=c+dc
                if 0<=nr<m and 0<=nc<n:
                    new_effort=max(effort,abs(heights[r][c]-heights[nr][nc]))
                    if new_effort<dp[nr][nc]:
                        dp[nr][nc]=new_effort
                        heapq.heappush(heap,(new_effort,nr,nc))
        return dp[m-1][n-1]
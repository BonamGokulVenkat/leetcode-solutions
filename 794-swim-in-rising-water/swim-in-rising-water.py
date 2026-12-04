class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        m=len(grid)
        n=len(grid[0])
        dp=[[float("inf")]*n for _ in range(m)]
        directions=[
            (0,1),(1,0),(0,-1),(-1,0)
        ]
        heap=[(grid[0][0],0,0)]
        dp[0][0]=grid[0][0]
        while heap:
            t,r,c=heapq.heappop(heap)
            if r==m-1 and c==n-1:
                return t
            if t>dp[r][c]:
                continue
            for dr,dc in directions:
                nr=dr+r
                nc=dc+c
                if 0<=nr<m and 0<=nc<n:
                    new_t=max(t,grid[nr][nc])
                    if new_t<dp[nr][nc]:
                        dp[nr][nc]=new_t
                        heapq.heappush(heap,(new_t,nr,nc))
        return dp[m-1][n-1]


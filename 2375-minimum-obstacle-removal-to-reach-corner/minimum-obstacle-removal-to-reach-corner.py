class Solution:
    def minimumObstacles(self, grid: list[list[int]]) -> int:
        m=len(grid)
        n=len(grid[0])
        dp=[[float("inf")]*(n+1) for _ in range(m+1)]
        dp[0][0]=0
        queue=deque([(0,0)])
        directions=[
            (0,1),(0,-1),(1,0),(-1,0)
        ]
        while queue:
            r,c=queue.popleft()
            for dr,dc in directions:
                nr=dr+r
                nc=dc+c
                if 0<=nr<m and 0<=nc<n:
                    cost=grid[nr][nc]
                    if dp[r][c]+cost<dp[nr][nc]:
                        dp[nr][nc]=dp[r][c]+cost
                        if cost==0:
                            queue.appendleft((nr,nc))
                        else:
                            queue.append((nr,nc))
        return dp[m-1][n-1]
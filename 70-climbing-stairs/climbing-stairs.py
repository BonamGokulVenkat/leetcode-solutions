class Solution:
    def climbStairs(self, n: int) -> int:
        cnt=0
        dp=[-1]*(n+1)
        def climb(i):
            if i==n:
                return 1
            if i>n:
                return 0
            if dp[i]!=-1:
                return dp[i]
            left=climb(i+1)
            right=climb(i+2)
            dp[i]=left+right
            return dp[i]
        return climb(0)
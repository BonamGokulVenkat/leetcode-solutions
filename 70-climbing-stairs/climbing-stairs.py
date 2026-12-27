class Solution:
    def climbStairs(self, n: int) -> int:
        dp=[-1]*(n+1)
        def help(n):
            if n<=2:
                return n
            if dp[n]!=-1:
                return dp[n]
            dp[n]=help(n-1)+help(n-2)
            return dp[n]
        return help(n)
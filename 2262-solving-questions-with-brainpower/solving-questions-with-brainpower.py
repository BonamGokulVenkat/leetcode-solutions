class Solution:
    def mostPoints(self, questions: list[list[int]]) -> int:
        n=len(questions)
        dp=[-1]*n
        def dfs(i):
            if i==n-1:
                return questions[n-1][0]
            if i>=n:
                return 0
            if dp[i]!=-1:
                return dp[i]
            dp[i]=max(questions[i][0]+dfs(i+questions[i][1]+1),dfs(i+1))
            return dp[i]
        return dfs(0)
class Solution:
    def mostPoints(self, questions: list[list[int]]) -> int:
        # n=len(questions)
        # dp=[-1]*n
        # def dfs(i):
        #     if i==n-1:
        #         return questions[n-1][0]
        #     if i>=n:
        #         return 0
        #     if dp[i]!=-1:
        #         return dp[i]
        #     dp[i]=max(questions[i][0]+dfs(i+questions[i][1]+1),dfs(i+1))
        #     return dp[i]
        # return dfs(0)

        n=len(questions)
        dp=[0]*(n+1)
        for i in range(n-1,-1,-1):
            p,b=questions[i]
            next_step=i+b+1
            take=p+(dp[next_step] if next_step<n else 0)
            not_take=dp[i+1]
            dp[i]=max(take,not_take)
        return dp[0]
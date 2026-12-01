class Solution:
    def rob(self, nums: list[int]) -> int:
        # n=len(nums)
        # dp=[-1]*n
        # def dfs(i):
        #     if i==n-1:
        #         return nums[i]
        #     if i>=n:
        #         return 0
        #     if dp[i]!=-1:
        #         return dp[i]
        #     dp[i]=max(nums[i]+dfs(i+2),dfs(i+1))
        #     return dp[i]
        # return dfs(0)

        n=len(nums)
        if n==1:
            return nums[0]
        prev2=0
        prev1=0
        for i in range(n):
            curr=max(nums[i]+prev2,prev1)
            prev2=prev1
            prev1=curr
        return prev1

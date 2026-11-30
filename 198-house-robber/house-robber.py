class Solution:
    def rob(self, nums: list[int]) -> int:
        n=len(nums)
        dp=[-1]*n
        # @lru_cache(None)
        def dfs(i):
            if i==0:
                return nums[0]
            if dp[i]!=-1:
                return dp[i]
            take=nums[i]
            if i>=2:
                take+=dfs(i-2)
            not_take=dfs(i-1)
            dp[i]=max(take,not_take)
            return dp[i]
        return dfs(n-1)
            
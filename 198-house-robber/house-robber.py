class Solution:
    def rob(self, nums: list[int]) -> int:
        n=len(nums)
        @lru_cache(None)
        def dfs(i):
            if i==0:
                return nums[0]
            take=nums[i]
            if i>=2:
                take+=dfs(i-2)
            not_take=dfs(i-1)
            return max(take,not_take)
        return dfs(n-1)
            
class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0

        # dp(i) = length of LIS starting at index i
        @lru_cache(maxsize=None)
        def dp(i: int) -> int:
            best = 1
            for j in range(i + 1, n):
                if nums[j] > nums[i]:
                    best = max(best, 1 + dp(j))
            return best

        return max(dp(i) for i in range(n))
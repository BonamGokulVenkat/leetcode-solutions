class Solution:
    def combinationSum4(self, nums: list[int], target: int) -> int:
        @lru_cache(None)
        def dfs(rem):
            if rem==0:
                return 1
            if rem<0:
                return 0
            best=0
            for num in nums:
                best+=dfs(rem-num)
            return best
        return dfs(target)
            
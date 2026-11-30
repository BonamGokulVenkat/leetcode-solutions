class Solution:
    def climbStairs(self, n: int) -> int:
        cnt=0
        @lru_cache(None)
        def climb(i):
            if i==n:
                return 1
            if i>n:
                return 0
            left=climb(i+1)
            right=climb(i+2)
            return left+right
        return climb(0)
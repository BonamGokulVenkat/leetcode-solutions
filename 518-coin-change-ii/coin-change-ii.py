class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        n=len(coins)
        @lru_cache(None)
        def dfs(rem,i):
            if rem==0:
                return 1
            if rem<0 or i==n:
                return 0
            return dfs(rem-coins[i],i)+dfs(rem,i+1)
        return dfs(amount,0)
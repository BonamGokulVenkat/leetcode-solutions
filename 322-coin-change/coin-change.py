class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        # @lru_cache(None)
        # def dfs(rem):
        #     if rem==0:
        #         return 0
        #     if rem<0:
        #         return float("inf")
        #     best=float("inf")
        #     for coin in coins:
        #         best=min(best,1+dfs(rem-coin))
        #     return best
        # ans=dfs(amount)
        # return -1 if ans == float('inf') else ans

        n=len(coins)
        @lru_cache(None)
        def dfs(rem,i):
            if rem==0:
                return 0
            if rem<0 or i==n:
                return float("inf")
            return min(1+dfs(rem-coins[i],i),dfs(rem,i+1))
        ans=dfs(amount,0)
        return -1 if ans==float("inf") else ans

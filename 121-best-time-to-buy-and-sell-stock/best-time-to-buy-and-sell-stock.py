class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_left=float("inf")
        ans=0
        for i in range(len(prices)):
            ans=max(ans,prices[i]-min_left)
            min_left=min(min_left,prices[i])
        return ans
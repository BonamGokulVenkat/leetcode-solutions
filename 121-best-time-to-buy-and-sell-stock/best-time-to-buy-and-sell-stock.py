class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minbrought=float("inf")
        ans=0
        for num in prices:
            ans=max(ans,num-minbrought)
            minbrought=min(minbrought,num)
        return ans
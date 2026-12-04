class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        max_prod=nums[0]
        min_prod=nums[0]
        ans=nums[0]
        for n in nums[1:]:
            temp=(n,n*max_prod,n*min_prod)
            max_prod=max(temp)
            min_prod=min(temp)
            ans=max(ans,max_prod)
        return ans

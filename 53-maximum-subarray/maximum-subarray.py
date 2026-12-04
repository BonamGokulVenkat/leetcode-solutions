class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        ans=nums[0]
        curr_max=nums[0]
        for i in range(1,len(nums)):
            curr_max=max(curr_max+nums[i],nums[i])
            ans=max(ans,curr_max)
        return ans
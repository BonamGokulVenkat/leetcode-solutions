class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        currSum=nums[0]
        ans=nums[0]
        for i in range(1,len(nums)):
            currSum=max(currSum+nums[i],nums[i])
            ans=max(currSum,ans)
        return ans
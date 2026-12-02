class Solution:
    def maximumDifference(self, nums: list[int]) -> int:
        min_left=float("inf")
        ans=-1
        for i in range(len(nums)):
            if nums[i] > min_left:         
                ans = max(ans, nums[i] - min_left)
            min_left=min(min_left,nums[i])
        return ans

class Solution:
    def rob(self, nums: list[int]) -> int:
        n=len(nums)
        if n==1:
            return nums[0]
        def find(nums):
            prev,curr=0,0
            for x in nums:
                prev,curr=curr,max(x+prev,curr)
            return curr
        return max(find(nums[:-1]),find(nums[1:]))
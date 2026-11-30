class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left=curr=0
        best=float("inf")
        for right in range(len(nums)):
            curr+=nums[right]
            while curr>=target:
                curr-=nums[left]
                best=min(best,right-left+1)
                left+=1
        return best if best!=float("inf") else 0

class Solution:
    def minOperations(self, nums: list[int], x: int) -> int:
        target=sum(nums)-x
        if target<0:
            return -1
        if target==0:
            return len(nums)
        left=curr=0
        best=-1
        for right in range(len(nums)):
            curr+=nums[right]
            while curr>target and left<=right:
                curr-=nums[left]
                left+=1
            if curr==target:
                best=max(best,right-left+1)
        return -1 if best==-1 else len(nums)-best
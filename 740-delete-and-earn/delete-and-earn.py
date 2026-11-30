class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        if not nums:
            return 0
        max_val=max(nums)
        points=[0]*(max_val+1)
        for v in nums:
            points[v]+=v
        prev1=0
        prev2=0
        for i in range(len(points)):
            curr=max(prev1,prev2+points[i])
            prev2=prev1
            prev1=curr
        return prev1
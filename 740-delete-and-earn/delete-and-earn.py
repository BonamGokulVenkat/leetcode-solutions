class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        if not nums:
            return 0
        max_num=max(nums)
        points=[0]*(max_num+1)
        for v in nums:
            points[v]+=v
        prev2=0
        prev1=0
        for i in range(len(points)):
            curr=max(prev1,prev2+points[i])
            prev2=prev1
            prev1=curr
        return prev1

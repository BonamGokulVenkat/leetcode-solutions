class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        if not nums:
            return 0
        max_int=max(nums)
        points=[0]*(max_int+1)
        for n in nums:
            points[n]+=n
        prev=curr=0
        for i in range(1,max_int+1):
            prev,curr=curr,max(curr,points[i]+prev)
        return curr

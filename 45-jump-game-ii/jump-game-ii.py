class Solution:
    def jump(self, nums: list[int]) -> int:
        n=len(nums)
        if n==1:
            return 0
        farthest=0
        curr_end=0
        ans=0
        for i in range(n-1):
            farthest=max(farthest,i+nums[i])
            if i>=curr_end:
                curr_end=farthest
                ans+=1
                if curr_end>=n:
                    break
        return ans
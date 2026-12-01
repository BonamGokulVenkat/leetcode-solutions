class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        n=len(nums)
        dp={}
        def find(i,target):
            if i==n:
                if target==0:
                    return 1
                else:
                    return 0
            key=(i,target)
            if key in dp:
                return dp[key]
            dp[key]=find(i+1,target+nums[i])+find(i+1,target-nums[i])
            return dp[key]
        return find(0,target)
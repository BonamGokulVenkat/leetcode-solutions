class Solution:
    def validPartition(self, nums: list[int]) -> bool:
        n=len(nums)
        dp={}
        def find(i):
            if i==n:
                return True
            if i in dp:
                return dp[i]
            if i+1<n and nums[i]==nums[i+1]:
                if find(i+2):
                    dp[i]=True
                    return True
            if i+2<n:
                a,b,c=nums[i:i+3]
                if (a==b==c) or ((a+1)==b==(c-1)):
                    if find(i+3):
                        dp[i]=True
                        return True
            dp[i]=False
            return False
        return find(0)
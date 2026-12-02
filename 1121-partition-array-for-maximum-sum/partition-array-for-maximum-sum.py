class Solution:
    def maxSumAfterPartitioning(self, nums: list[int], k: int) -> int:
        n=len(nums)
        dp={}
        def find(i):
            if i==n:
                return 0
            if i in dp:
                return dp[i]
            max_num = 0
            ans = 0
            for j in range(1,k+1):
                length=i+j
                if length>n:
                    break
                max_num=max(max_num,nums[length-1])
                ans=max(ans,max_num*j+find(length))
            dp[i]=ans
            return ans
        return find(0)
                
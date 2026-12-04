class Solution:
    def findNumberOfLIS(self, nums: list[int]) -> int:
        n=len(nums)
        dp=[1]*n
        cnt=[1]*n
        for i in range(n):
            for j in range(i):
                if nums[i]>nums[j]:
                    if dp[i]<dp[j]+1:
                        dp[i]=dp[j]+1
                        cnt[i]=cnt[j]
                    elif dp[i]==dp[j]+1:
                        cnt[i]+=cnt[j]
        max_cnt=max(dp)
        return sum(c for l,c in zip(dp,cnt) if l==max_cnt)

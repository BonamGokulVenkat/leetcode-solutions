class Solution:
    def lengthOfLIS(self, nums: list[int]) -> int:
        n=len(nums)
        if n==0:
            return 0
        
        @lru_cache(None)
        def find(i):
            if i==n:
                return 0
            take=1
            for j in range(i+1,n):
                if nums[i]<nums[j]:
                    take=max(take,1+find(j))
            return take
        return max(find(i) for i in range(n))
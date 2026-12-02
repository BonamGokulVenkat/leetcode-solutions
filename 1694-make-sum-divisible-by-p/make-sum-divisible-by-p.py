class Solution:
    def minSubarray(self, nums: list[int], p: int) -> int:
        total=sum(nums)
        target=total%p
        if target==0:
            return 0
        seen=defaultdict(int)
        seen[0]=-1
        currSum=0
        n=len(nums)
        ans=n
        for i in range(len(nums)):
            currSum=(currSum+nums[i])%p
            rem=(currSum-target)%p
            if rem in seen:
                ans=min(ans,i-seen[rem])
            seen[currSum]=i
        return ans if ans!=n else -1
class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        n=len(nums)
        curr=0
        seen={0:-1}
        for r in range(n):
            curr+=nums[r]
            rem=curr%k
            if rem in seen:
                if r-seen[rem]>=2:
                    return True
            else:
                seen[rem]=r
        return False
            
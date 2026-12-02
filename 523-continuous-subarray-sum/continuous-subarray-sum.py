class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        n=len(nums)
        prefix=defaultdict(int)
        prefix[0]=-1
        currSum=0
        for i in range(len(nums)):
            currSum+=nums[i]
            rem=currSum%k
            if rem in prefix:
                if i-prefix[rem]>=2:
                    return True
            else:
                prefix[rem]=i
        return False

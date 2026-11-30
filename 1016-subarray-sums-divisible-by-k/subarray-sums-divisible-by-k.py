class Solution:
    def subarraysDivByK(self, nums: list[int], k: int) -> int:
        currSum=0
        rems=defaultdict(int)
        rems[0]=1
        res=0
        for r in range(len(nums)):
            currSum+=nums[r]
            rem=currSum%k
            res+=rems[rem]
            rems[rem]+=1
        return res
class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        prefix=defaultdict(int)
        prefix[0]=1
        sum=ans=0
        for n in nums:
            sum+=n
            diff=sum-goal
            ans+=prefix[diff]
            prefix[sum]+=1
        return ans

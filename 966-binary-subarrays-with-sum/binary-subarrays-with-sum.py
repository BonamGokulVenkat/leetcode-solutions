class Solution:
    def numSubarraysWithSum(self, nums: list[int], k: int) -> int:
        # prefix=defaultdict(int)
        # prefix[0]=1
        # sum=ans=0
        # for n in nums:
        #     sum+=n
        #     diff=sum-goal
        #     ans+=prefix[diff]
        #     prefix[sum]+=1
        # return ans

        prefix=defaultdict(int)
        prefix[0]=1
        sum=0
        ans=0
        for n in nums:
            sum+=n
            diff=sum-k
            ans+=prefix[diff]
            prefix[sum]+=1
        return ans

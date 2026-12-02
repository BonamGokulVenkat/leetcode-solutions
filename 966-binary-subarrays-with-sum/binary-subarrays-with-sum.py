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

        def atMost(k):
            if k<0: return 0
            l=sum=ans=0
            for r in range(len(nums)):
                sum+=nums[r]%2
                while sum>k:
                    sum-=nums[l]%2
                    l+=1
                ans+=r-l+1
            return ans
        return atMost(k)-atMost(k-1)

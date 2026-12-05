class Solution:
    def numberOfSubarrays(self, nums: list[int], goal: int) -> int:
        # def atMost(k):
        #     if k<0: return 0
        #     l=sum=ans=0
        #     for r in range(len(nums)):
        #         sum+=nums[r]%2
        #         while sum>k:
        #             sum-=nums[l]%2
        #             l+=1
        #         ans+=r-l+1
        #     return ans
        # return atMost(k)-atMost(k-1)

        prefix=defaultdict(int)
        prefix[0]=1
        sum=ans=0
        for n in nums:
            sum+=n%2
            diff=sum-goal
            ans+=prefix[diff]
            prefix[sum]+=1
        return ans
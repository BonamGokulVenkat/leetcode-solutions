class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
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
        
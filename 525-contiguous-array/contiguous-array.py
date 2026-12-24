class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        seen={0:-1}
        prefix=0
        ans=0
        for i,n in enumerate(nums):
            prefix+=1 if n==1 else -1
            if prefix in seen:
                ans=max(ans,i-seen[prefix])
            else:
                seen[prefix]=i
        return ans
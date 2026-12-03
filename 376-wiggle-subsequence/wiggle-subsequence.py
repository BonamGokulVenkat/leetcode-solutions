class Solution:
    def wiggleMaxLength(self, nums: list[int]) -> int:
        n=len(nums)
        if n==1:
            return 1
        prev_end=nums[0]
        ans=1
        sign=None
        for i in range(1,n):
            if nums[i]-prev_end==0: continue
            new_sign=True if nums[i]-prev_end>0 else False
            prev_end=nums[i]
            if sign!=new_sign:
                ans+=1
                sign=new_sign
        return ans

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        res=[]
        n=len(nums)
        nums.sort()
        for i in range(n-2):
            if i>0 and nums[i]==nums[i-1]:
                continue
            if nums[i]>0:
                break
            lo,hi=i+1,n-1
            while lo<hi:
                sum=nums[i]+nums[lo]+nums[hi]
                if sum>0:
                    hi-=1
                elif sum<0:
                    lo+=1
                else:
                    res.append([nums[i],nums[lo],nums[hi]])
                    lo+=1
                    hi-=1
                    while lo<hi and nums[lo]==nums[lo-1]:
                        lo+=1
                    while lo<hi and nums[hi]==nums[hi+1]:
                        hi-=1
        return res


        
        
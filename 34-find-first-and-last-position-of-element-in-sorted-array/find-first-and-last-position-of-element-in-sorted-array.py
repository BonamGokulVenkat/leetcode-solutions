class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        n=len(nums)
        def bs(first,last):
            l=0
            h=len(nums)-1
            ans=-1
            while l<=h:
                m=l+(h-l)//2
                if nums[m]==target:
                    ans=m
                    if first:
                        h=m-1
                    elif last:
                        l=m+1
                elif nums[m]>target:
                    h=m-1
                else:
                    l=m+1
            return ans
        first=bs(True,False)
        last=bs(False,True)
        return [first,last]
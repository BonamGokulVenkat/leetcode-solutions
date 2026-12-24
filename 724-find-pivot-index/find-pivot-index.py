class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        prefix=0
        total=sum(nums)
        for i,n in enumerate(nums):
            curr_total=total-n
            rem_half=curr_total-prefix
            if prefix==rem_half:
                return i
            prefix+=n
        return -1

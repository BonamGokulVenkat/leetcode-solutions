class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        max_sum = min_sum = 0
        curr_max = curr_min = 0
        for x in nums:
            curr_max=max(x,curr_max+x)
            curr_min=min(x,curr_min+x)
            max_sum=max(max_sum,curr_max)
            min_sum=min(min_sum,curr_min)
        return max(max_sum,-min_sum)
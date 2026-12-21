class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen=dict()
        for i,num in enumerate(nums):
            rem=target-num
            if rem in seen:
                return [i,seen[rem]]
            seen[num]=i
        return [-1,-1]
        

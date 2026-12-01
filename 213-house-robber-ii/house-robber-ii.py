class Solution:
    def rob(self, nums: list[int]) -> int:
        # n=len(nums)
        # if n==1:
        #     return nums[0]
        # dp=[[-1]*n for _ in range(n)]
        # def find(i,j):
        #     if i==j:
        #         return nums[i]
        #     if i>j:
        #         return 0
        #     if dp[i][j]!=-1:
        #         return dp[i][j]
        #     dp[i][j]=max(nums[i]+find(i+2,j),find(i+1,j))
        #     return dp[i][j]
        # return max(find(0,n-2),find(1,n-1))
        n=len(nums)
        if n==1:
            return nums[0]
        def find(nums):
            prev,curr=0,0
            for x in nums:
                prev,curr=curr,max(curr,x+prev)
            return curr
        return max(find(nums[:-1]),find(nums[1:]))
    
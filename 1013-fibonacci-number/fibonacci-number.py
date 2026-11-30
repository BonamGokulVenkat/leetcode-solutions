class Solution:
    def fib(self, n: int) -> int:
        prev1=1
        prev2=0
        res=0
        for i in range(n):
            res=prev1+prev2
            prev2=prev1
            prev1=res
        return prev2
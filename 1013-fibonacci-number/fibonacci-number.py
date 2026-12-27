class Solution:
    def fib(self, n: int) -> int:
        if n<2:
            return n
        prev1, prev2=0,1
        for _ in range(2,n+1):
            prev1,prev2=prev2,prev1+prev2
        return prev2
class Solution:
    def fib(self, n: int) -> int:
        # if n<2:
        #     return n
        # prev1=1
        # prev2=0
        # res=0
        # for i in range(2,n+1):
        #     res=prev1+prev2
        #     prev2=prev1
        #     prev1=res
        # return prev1
        dp=[-1]*(n+1)
        def fib(i):
            if i<2:
                return i
            if dp[i]!=-1:
                return dp[i]
            dp[i]=fib(i-1)+fib(i-2)
            return dp[i]
        return fib(n)
class Solution:
    def numDecodings(self, s: str) -> int:
        n=len(s)
        dp=[-1]*n
        def find(i):
            if i==n:
                return 1
            if s[i]=='0':
                return 0
            if dp[i]!=-1:
                return dp[i]
            ways=find(i+1)
            if i+1<n and '10'<=s[i:i+2]<='26':
                ways+=find(i+2)
            dp[i]=ways
            return ways
        return find(0)

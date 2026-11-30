class Solution:
    def minCut(self, s: str) -> int:
        n=len(s)
        dp=[[False]*n for _ in range(n)]
        mincuts=[0]*n
        for i in range(n):
            mincuts[i]=i
            for j in range(i+1):
                if s[i]==s[j] and (i-j<=2 or dp[j+1][i-1]):
                    dp[j][i]=True
                    if j==0:
                        mincuts[i]=0
                    else:
                        mincuts[i]=min(mincuts[i],1+mincuts[j-1])
        return mincuts[n-1]
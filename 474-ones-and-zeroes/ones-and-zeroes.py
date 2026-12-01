class Solution:
    def findMaxForm(self, strs: list[str], m: int, n: int) -> int:
        dp={}
        N=len(strs)
        def find(i,m,n):
            if i==len(strs):
                return 0
            key=(i,m,n)
            if key in dp:
                return dp[key]
            dp[key]=find(i+1,m,n)
            mc=strs[i].count("0")
            nc=strs[i].count("1")
            if mc<=m and nc<=n:
                dp[key]=max(dp[key],1+find(i+1,m-mc,n-nc))
            return dp[key]
        return find(0,m,n)

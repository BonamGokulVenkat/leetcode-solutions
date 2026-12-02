class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        n=len(s)
        wordSet=set(wordDict)
        dp={}
        def find(i):
            if i==n:
                return True
            if i in dp:
                return dp[i]
            for j in range(i+1,n+1):
                if s[i:j] in wordSet and find(j):
                    dp[i]=True
                    return True
            dp[i]=False
            return False
        return find(0)
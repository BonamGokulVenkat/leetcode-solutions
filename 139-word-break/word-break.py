class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        n=len(s)
        wordSet=set(wordDict)
        @lru_cache(None)
        def find(i):
            if i==n:
                return True
            for j in range(i+1,n+1):
                if s[i:j] in wordSet and find(j):
                    return True
            return False
        return find(0)
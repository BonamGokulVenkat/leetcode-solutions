from functools import lru_cache

class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)
        
        # Precompute palindrome table: pal[i][j] = s[i..j] is palindrome
        pal = [[False] * n for _ in range(n)]
        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j - i <= 2 or pal[i + 1][j - 1]):
                    pal[i][j] = True
        
        @lru_cache(maxsize=None)
        def dp(i: int) -> int:
            if pal[i][n - 1]:
                return 0
            
            best = float('inf')
            for j in range(i, n - 1):
                if pal[i][j]:
                    best = min(best, 1 + dp(j + 1))
            return best
        
        return dp(0)
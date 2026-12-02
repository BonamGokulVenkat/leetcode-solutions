class Solution:
    def numDecodings(self, s: str) -> int:
        n=len(s)
        @lru_cache(None)
        def find(i):
            if i==n:
                return 1
            if i>n or s[i]=='0':
                return 0
            ans=find(i+1)
            if i<n-1:
                two=int(s[i:i+2])
                if 10<=two<=26:
                    ans+=find(i+2)
            return ans
        return find(0)
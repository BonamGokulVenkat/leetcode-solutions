class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()
        j=len(g)-1
        i=len(s)-1
        cnt=0
        while i>=0 and j>=0:
            if s[i]>=g[j]:
                cnt+=1
                j-=1
                i-=1
            elif s[i]<g[j]:
                j-=1
        return cnt
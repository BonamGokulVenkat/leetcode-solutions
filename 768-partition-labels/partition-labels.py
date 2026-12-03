class Solution:
    def partitionLabels(self, s: str) -> list[int]:
        lastIndex={}
        for i,ch in enumerate(s):
            lastIndex[ch]=i
        end=0
        ans=[]
        size=0
        for i,ch in enumerate(s):
            size+=1
            end=max(end,lastIndex[ch])
            if i==end:
                ans.append(size)
                size=0
        return ans
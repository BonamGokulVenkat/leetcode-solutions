class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        total=sum(stones)
        target=total//2
        n=len(stones)
        @lru_cache(None)
        def find(i,target):
            if target==0:
                return True
            if target<0 or i==n:
                return False
            return find(i+1,target-stones[i]) or find(i+1,target)
        for s in range(target,-1,-1):
            if find(0,s):
                return total-2*s
        return 0
            
    
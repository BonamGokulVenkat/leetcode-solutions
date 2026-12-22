class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq=sorted(Counter(s).values())
        drop=max(0,len(freq)-k)
        return sum(freq[:drop])
class Solution:
    def maxDistance(self, position: list[int], m: int) -> int:
        position.sort()
        l=1
        r=position[-1]-position[0]
        def isPossible(mid):
            cnt=1
            prev=position[0]
            for i in range(len(position)):
                if position[i]-prev>=mid:
                    cnt+=1
                    prev=position[i]
                    if cnt>=m:
                        return True
            return False
        while l<r:
            mid=l+(r-l+1)//2
            if isPossible(mid):
                l=mid
            else:
                r=mid-1
        return l
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        l , r = 1, max(piles)
        res = r 
        while l <= r:
            m = (l + r)//2
            count = 0
            for i in range(len(piles)):
                count += math.ceil(float(piles[i])/m)
                print(count)
            if count <= h:
                res = m
                r = m - 1
            else:
                l = m + 1
        return res 

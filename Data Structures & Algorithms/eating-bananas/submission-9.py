class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        start = 1
        end = max(piles)
        res = end
        while start <= end:
            time = 0 
            k = (start + end) // 2
            for i in piles:
                time += (i + k -1 ) // k
            if time <= h:
                res = k
                end = k-1
            else:
                start = k + 1
        return res
            
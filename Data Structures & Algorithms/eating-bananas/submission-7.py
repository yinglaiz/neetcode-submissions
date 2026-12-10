class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        end = max(piles)
        start = 1
        res = end
        while start <= end:
            k =  start + (end - start) // 2
            time = 0
            for i in piles:
                time += (i + k - 1) // k 
            if time <= h :
                res = k
                end = k -1
            else:
                start = k+1
        return res
import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # hours = sum of ceil(pile /k)
        # binary search the speed from 1 to the largest pile

        lo, hi = 1, max(piles)
        res = 0

        while lo <= hi:
            mid = (lo + hi) // 2

            total_hours = sum(math.ceil(p / mid) for p in piles)
            

            if total_hours <= h:
                hi = mid - 1
                res = mid
            elif total_hours > h:
                lo = mid + 1

        return res

            



            

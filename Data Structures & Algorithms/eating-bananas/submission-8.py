class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lo, hi = 1, max(piles)


        while lo <= hi:
            mid = (lo + hi) // 2

            hours = sum(math.ceil(p/mid) for p in piles)
            if hours <= h:
                hi = mid - 1
            elif hours > h:
                lo = mid + 1

        return lo

            
            




        
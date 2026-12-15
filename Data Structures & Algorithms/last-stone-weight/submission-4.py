class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)

        
        while len(stones) > 1:
            y = heapq.heappop_max(stones)
            x = heapq.heappop_max(stones)

            if x == y:
                # both stones are destroyed so continue since they are alr popped off?
                continue
            elif x < y:
                diff = y - x
                heapq.heappush_max(stones, diff)
        
        if len(stones) == 0:
            return 0
        elif len(stones) == 1:
            return stones[0]


        
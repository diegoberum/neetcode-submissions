class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        maxHeap = []
        res = []

        # loop over points
        for point in points:
            x, y = point[0], point[1]

            dist = x**2 + y**2

            heapq.heappush(maxHeap, (-dist, point))

            if len(maxHeap) > k:
                heapq.heappop(maxHeap)
        
        for d, p in maxHeap:
            res.append(p)
        
        return res


        
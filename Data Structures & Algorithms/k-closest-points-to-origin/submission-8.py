class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:

        minHeap = []
        res = []

        # loop over points
        for point in points:
            x, y = point[0], point[1]

            dist = x**2 + y**2

            heapq.heappush(minHeap, (-dist, point))

            if len(minHeap) > k:
                heapq.heappop(minHeap)
        
        for d, p in minHeap:
            res.append(p)
        
        return res


        
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        counts = Counter(tasks)
        heap = [-c for c in counts.values()]
        heapq.heapify(heap) # tasks left
        q = deque() # [cnt, when we can work on task again]
        cycles = 0

        while heap or q:
            cycles += 1

            if heap:
                cnt = heapq.heappop(heap) + 1

                if cnt != 0:
                    q.append([cnt, cycles + n])

            if q and q[0][1] == cycles:
                heapq.heappush(heap, q.popleft()[0])
        
        return cycles




        
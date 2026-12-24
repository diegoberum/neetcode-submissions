class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        q = deque()
        counts = Counter(tasks)

        cycles = 0
        maxHeap = [-c for c in counts.values()]
        heapq.heapify(maxHeap)


        while maxHeap or q:

            cycles += 1
            if maxHeap:
                cnt = heapq.heappop(maxHeap) + 1
                if cnt != 0:
                    q.append([cnt, cycles + n])
            
            if q and q[0][1] == cycles:
                heapq.heappush(maxHeap, q.popleft()[0])
        
        return cycles
            
            

        
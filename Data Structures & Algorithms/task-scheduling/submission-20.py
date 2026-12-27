class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)

        maxHeap = [-c for c in counts.values()]
        heapq.heapify(maxHeap)

        q = deque()
        cycles = 0

        while maxHeap or q:
            cycles += 1

            if maxHeap:
                cnt = heapq.heappop(maxHeap) + 1

                if cnt != 0:
                    q.append([cnt, cycles + n])
            
            if q and q[0][1] == cycles:
                heapq.heappush(maxHeap, q.popleft()[0])
        
        return cycles 


            





        
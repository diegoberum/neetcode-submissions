class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        # pseudo code
        pq = []
        cycles = 0
        task_count = Counter(tasks)
        q = deque()
        
        for counts in task_count.values():
            heapq.heappush(pq, (-counts))
        
        while pq or q:
            cycles += 1

            if pq:
                cnt = heapq.heappop(pq) + 1
                if cnt != 0:
                    q.append([cnt, cycles + n])
            
            if q and q[0][1] == cycles:
                heapq.heappush(pq, q.popleft()[0])
        

        return cycles 


        
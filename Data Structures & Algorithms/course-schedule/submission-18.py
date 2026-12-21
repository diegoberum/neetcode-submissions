class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        q = deque()
        indegree = [0] * numCourses
        adj = [[] for _ in range(numCourses)]

        numTaken = 0

        for a, b in prerequisites: 
            adj[b].append(a)
            indegree[a] += 1
        

        # add courses already at 0 to queue

        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)
        
        # bfs
        while q:
            course = q.popleft()
            numTaken += 1

            for i in adj[course]:
                indegree[i] -= 1
                if indegree[i] == 0:
                    q.append(i)    
        
        return numCourses == numTaken


        
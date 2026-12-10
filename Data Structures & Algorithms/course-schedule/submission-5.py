class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        adj = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses
        q = deque()
        numTaken = 0

        if not prerequisites:
            return True

        for a, b in prerequisites: 
            adj[b].append(a)
            indegree[a] += 1
        
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)
        
        while q:
            
            course = q.popleft()
            numTaken += 1   
            for nei in adj[course]:
                indegree[nei] -= 1

                if indegree[nei] == 0:
                    q.append(nei)
        
        return numTaken == numCourses

        
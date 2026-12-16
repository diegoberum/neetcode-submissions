class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        indegree = [0] * numCourses
        adj = [[] for _ in range(numCourses)]
        numTaken = 0

        # loop over prereq and initialize our two arrays
        for a, b in prerequisites: 
            adj[b].append(a)
            indegree[a] += 1
        
        q = deque()
    
        for i in range(len(indegree)):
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
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        

        numTaken = 0
        indegree = [0] * numCourses # keeps track of ones at 0
        adj = [[] for _ in range(numCourses)] # adj list since its not a graph
        q = deque()

        # loop over and add things to adj list
        for a, b in prerequisites:
            adj[b].append(a) # adding courses to adj list that are pre-req
            indegree[a] += 1 # for that course add how many pre-req you need to take

        
        # add ones already at 0
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)
        
        # perform bfs
        while q:
            
            course = q.popleft()
            numTaken += 1

            for nei in adj[course]:

                indegree[nei] -= 1

                if indegree[nei] == 0:
                    q.append(nei)
        
        return numTaken == numCourses

        
        
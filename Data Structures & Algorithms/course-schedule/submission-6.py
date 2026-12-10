class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        # for problems that arent grids, we use adjacency lists to visit neighbors
        adj = [[] for _ in range(numCourses)]

        # indegree is how many prereqa you need
        indegree = [0] * numCourses
        q = deque()
        numTaken = 0 # keep track of num courses taken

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

        
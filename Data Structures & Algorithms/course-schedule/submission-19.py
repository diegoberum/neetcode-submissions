class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        numTaken = 0
        adj = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses
        q = deque()


        for a, b in prerequisites:
            adj[b].append(a)
            indegree[a] += 1

        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)
                
        while q:

            course = q.popleft()

            for nei in adj[course]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    q.append(nei)
        
            numTaken += 1
        
        return numTaken == numCourses


            




        
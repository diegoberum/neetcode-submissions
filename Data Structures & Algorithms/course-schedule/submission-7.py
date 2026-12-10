class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        # for problems that arent grids, we use adjacency lists to visit neighbors
        adj = [[] for _ in range(numCourses)]

        # indegree is how many prereqa you need
        indegree = [0] * numCourses
        q = deque()
        numTaken = 0 # keep track of num courses taken

        # like rotting oranges, add the indegree and adjacency by looping over prereq
        for a, b in prerequisites: 
            adj[b].append(a)
            indegree[a] += 1
        
        # append the ones already at 0 to q, means you dont need prereq
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)
        
        # bfs starts here
        while q:
            # pop from q, when popping that means its taken
            course = q.popleft()
            numTaken += 1
            # for neighbors loop
            for nei in adj[course]:
                indegree[nei] -= 1
                # if it reaches 0 add it to q
                if indegree[nei] == 0:
                    q.append(nei)
        
        return numTaken == numCourses

        
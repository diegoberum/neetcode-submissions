class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        rows, cols = len(grid), len(grid[0])
        visit = set()
        res = 0

        def dfs(r, c):

            # base case 
            # check if out of bounds first, then check if in visit or if its '0'
            if min(r, c) < 0 or r == rows or c == cols or (r, c) in visit or grid[r][c] == '0':
                return
            
            # add (r, c) to visit set
            visit.add((r,c))
            # perform dfs on neighbors in 4 directions
            dfs(r + 1, c)
            dfs(r - 1, c)
            dfs(r, c + 1)
            dfs(r, c - 1)

            # dont need to remove it since not backtracking and want to keep them in visit
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1' and (r, c) not in visit:
                    dfs(r, c)
                    res += 1
        return res
        
        




        
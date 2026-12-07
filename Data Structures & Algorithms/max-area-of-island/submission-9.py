class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        rows, cols = len(grid), len(grid[0])
        visit = set()
        area = 0
        maxArea = 0


        def dfs(r, c):
            area = 0
            # base case
            if min(r, c) < 0 or r == rows or c == cols or (r, c) in visit or grid[r][c] == 0:
                return 0
            
            # add it to visit
            visit.add((r,c))
            # perform dfs on neighbors
            area += dfs(r + 1, c)
            area += dfs(r - 1, c)
            area += dfs(r, c + 1)
            area += dfs(r, c - 1)

            area += 1

            return area



            # add area functionality here


        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r, c) not in visit:
                    area = dfs(r, c)
        
                maxArea = max(maxArea, area)
        return maxArea

        
        
        
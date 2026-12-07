class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        ROWS, COLS = len(grid), len(grid[0])
        res = 0
        visited = set()

        def dfs(grid, r, c):

            if min(r, c) < 0 or r == ROWS or c == COLS or (r, c) in visited or grid[r][c] == '0':
                return

            visited.add((r, c))

            dfs(grid, r + 1, c)
            dfs(grid, r - 1, c)
            dfs(grid, r, c + 1)
            dfs(grid, r, c - 1)

    
            
        for r in range(ROWS):
            for c in range(COLS):

                if (r, c) not in visited and grid[r][c] == '1':
                    dfs(grid, r, c)
                    res += 1
        return res
        




        
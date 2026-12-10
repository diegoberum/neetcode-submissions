class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        fresh = 0
        minutes = 0
        rotten = deque()
        directions = [(1, 0), (-1, 0), (0, -1), (0, 1)]

        # getting fresh count and adding all rotten fruits to queue
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                
                elif grid[r][c] == 2:
                    rotten.append((r, c))
        
        while rotten and fresh > 0: # loop over q while it is not empty and we have fresh fruit
            for _ in range(len(rotten)):

                r, c = rotten.popleft()

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                        
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1
                        rotten.append((nr, nc))
                    
            minutes += 1

        if fresh == 0:
            return minutes

        return -1

        

        
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh = 0
        row, col = len(grid), len(grid[0])
        q = deque()
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        minutes = 0

        # keeps track of all fresh fruit and add rotten ones to queue
        for r in range(row):
            for c in range(col):
                if grid[r][c] == 1:
                    fresh += 1
                
                if grid[r][c] == 2:
                    q.append((r, c))
        

        while q and fresh > 0:
            for _ in range(len(q)):
                r, c = q.popleft()
                

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if 0 <= nr < row and 0 <= nc < col and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        q.append((nr, nc))
                        fresh -= 1
                        
            minutes += 1
        return minutes if fresh == 0 else -1

            
        



        
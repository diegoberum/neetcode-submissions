class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]
        q = deque() # coords of rotten fruits
        fresh = 0 # how many fresh fruits there are
        rows, cols = len(grid), len(grid[0])
        minutes = 0

        # add all rotten fruits to queue and find total fresh fruits
        for r in range(rows):
            for c in range(cols):

                if grid[r][c] == 1:
                    fresh += 1
                
                if grid[r][c] == 2:
                    q.append((r,c))
        
        # while our q is not empty and fresh > 0 (if we dont have any fresh fruit, why iterate and if q empty that means no more rotten fruit)
        while q and fresh > 0:
            # pop from queue
            for _ in range(len(q)):
                r, c = q.popleft()
            #check neighbors
                for dr, dc in directions:
                    nr, nc = dr + r, dc + c

                # if neighbor is a fresh fruit, then turn it to rotten and add it to q
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1 and (nr, nc) not in q:
                        grid[nr][nc] = 2
                        q.append((nr, nc))
                        fresh -= 1
            minutes += 1

        return minutes if fresh == 0 else -1
                
class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:

        rows , cols = len(image), len(image[0])

        
        original_color = image[sr][sc]
        if original_color == color:
            return image
        
        queue = deque([(sr, sc)])
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while queue:
            image[sr][sc] = color
            for _ in range(len(queue)):
                r, c = queue.popleft()

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if (0 <= nr < rows and 0 <= nc < cols and original_color == image[nr][nc]):
                        queue.append((nr, nc))
                        image[nr][nc] = color
        
        return image
                    


        
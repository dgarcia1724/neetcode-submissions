class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # 1st gather all 0 chests 
        rows, cols = len(grid), len(grid[0])

        visited = set()
        q = collections.deque()

        distance = 0
        directions = [
            [0,1],
            [1,0],
            [-1,0],
            [0,-1],
        ]

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    q.append((r,c))
                    visited.add((r,c))
        
        while q:
            # go through each in current level
            for _ in range(len(q)):
                r,c = q.popleft()
                grid[r][c] = distance
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if (
                        nr < 0 or nr >= rows or 
                        nc < 0 or nc >= cols or
                        (nr, nc) in visited or grid[nr][nc] == -1
                    ):
                        continue
                    visited.add((nr, nc))
                    q.append((nr, nc))
            
            distance += 1


        
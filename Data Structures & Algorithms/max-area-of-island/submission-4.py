class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        maxArea = 0
        visited = set()
        directions = [
            [0,1],
            [1,0],
            [-1,0],
            [0,-1],
        ]


        def dfs(r,c):
            if (
                r < 0 or r >= rows or
                c < 0 or c >= cols or
                (r,c) in visited or
                grid[r][c] == 0
            ):
                return 0
            visited.add((r,c))
            output = 0
            output += 1
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                output += dfs(nr, nc)
            return output
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r,c) not in visited:
                    maxArea = max(maxArea, dfs(r,c))
        return maxArea


        
class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        perimeter = 0
        visited = set()

        # dfs
        # when encounter edge, like out of bounds or water, then add 1 to perimeter 

        # when go over visited cell, return 

        # when encounter new land, visited all sides
        def dfs(r,c):
            nonlocal perimeter

            if (
                r < 0 or r >= rows or
                c < 0 or c >= cols or
                grid[r][c] == 0
            ):
                perimeter += 1
                return 
            
            if (r,c) in visited:
                return
            
            visited.add((r,c))
            dfs(r+1,c)
            dfs(r-1,c)
            dfs(r,c+1)
            dfs(r,c-1)



        # for loop through all & only do 1st island
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    dfs(r,c)
                    return perimeter
        
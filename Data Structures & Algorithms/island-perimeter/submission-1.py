class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        perimeter = 0

        for r in range(rows):
            for c in range(cols):
                # check if island 
                # if island, then add all edges from it.
                if grid[r][c] == 1:
                    # out of bounds or water (0)
                    if r-1 < 0 or grid[r-1][c] == 0:
                        perimeter += 1
                    if r+1 >= rows or grid[r+1][c] == 0:
                        perimeter += 1
                    if c-1 < 0 or grid[r][c-1] == 0:
                        perimeter += 1
                    if c+1 >= cols or grid[r][c+1] == 0:
                        perimeter += 1
        
        return perimeter


        
# 1. Problem
# Given a grid of land (1) and water (0), return the island's perimeter.

# 2. Example
# Input: grid = [[1, 1],
#                [1, 0]]
# Output: 8

# 3. Approach
# Use DFS to explore the island in all four directions.
# Each time we reach water or go out of bounds, we find
# an exposed edge that contributes 1 to the perimeter.
# Use a visited set to avoid revisiting land cells.

# 4. Implementation
class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        visited = set()  # Stores explored land cells (r, c).

        def dfs(r, c):
            # Water or out of bounds represents an exposed edge.
            if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == 0:
                return 1

            # Previously visited land contributes no additional perimeter.
            if (r, c) in visited:
                return 0

            visited.add((r, c))

            # Sum the perimeter contributions from all four directions.
            perimeter = (
                dfs(r, c + 1) +
                dfs(r + 1, c) +
                dfs(r, c - 1) +
                dfs(r - 1, c)
            )
            return perimeter

        # Start DFS from the first land cell since there is only one island.
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    return dfs(r, c)

        # return 0

# 5. Time & Space Complexity
# Time: O(rows * cols) — each land cell is explored once,
# and finding the first land cell may require scanning the grid.
# Space: O(rows * cols) — visited set and recursion stack.
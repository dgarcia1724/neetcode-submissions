# 1. Problem:
# Given a grid of heights, return all cells from which water
# can flow to both the Pacific and Atlantic oceans.
# Water can only flow to adjacent cells of equal or lower height.

# 2. Example:
# Input:  [[1, 2],
#          [4, 3]]
# Output: [[0, 1], [1, 0], [1, 1]]

# 3. Approach (Reverse DFS + Hash Sets):
# - Instead of searching from every cell toward both oceans,
#   reverse the search and start DFS from each ocean's borders.
# - Since we reverse the direction of water flow, only move
#   to neighboring cells of equal or greater height.
# - Use two hash sets to track cells reachable from each ocean.
# - Cells present in both sets can flow to both oceans.
# - This avoids repeatedly exploring the same cells.

# 4. Implementation:
class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        pac, atl = set(), set()  # Cells reachable from each ocean

        def dfs(r, c, visit, prevHeight):
            # Skip visited, out-of-bounds, and lower-height cells
            if ((r, c) in visit or
                r < 0 or c < 0 or
                r == ROWS or c == COLS or
                heights[r][c] < prevHeight
            ):
                return

            visit.add((r, c))

            # Explore neighbors in reverse water-flow direction
            dfs(r + 1, c, visit, heights[r][c])
            dfs(r - 1, c, visit, heights[r][c])
            dfs(r, c + 1, visit, heights[r][c])
            dfs(r, c - 1, visit, heights[r][c])

        # Start DFS from the top (Pacific) and bottom (Atlantic)
        for c in range(COLS):
            dfs(0, c, pac, -1)
            dfs(ROWS - 1, c, atl, -1)

        # Start DFS from the left (Pacific) and right (Atlantic)
        for r in range(ROWS):
            dfs(r, 0, pac, -1)
            dfs(r, COLS - 1, atl, -1)

        # Collect cells that can reach both oceans
        res = []
        for r in range(ROWS):
            for c in range(COLS):
                if (r, c) in pac and (r, c) in atl:
                    res.append([r, c])

        return res

# 5. Time & Space Complexity:
# Time:  O(R * C) - each cell is visited at most once per ocean.
# Space: O(R * C) - visited sets and DFS recursion stack.
# R = number of rows, C = number of columns.
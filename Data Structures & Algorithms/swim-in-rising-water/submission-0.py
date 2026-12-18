# 1. Problem:
# Find the minimum time required to travel from the top-left
# to the bottom-right cell.
# At time t, we can only enter cells with elevation <= t.


# 2. Example:
# grid = [[0, 2],
#         [1, 3]]
#
# Path: 0 -> 1 -> 3
# Output: 3


# 3. Approach (Modified Dijkstra):
# - Use a min-heap to explore the cell with the smallest
#   required time from the source.
# - Unlike standard Dijkstra's, we minimize the maximum
#   elevation along the path rather than the sum of edge weights.
# - The first time we pop a cell, its minimum time is finalized.


# 4. Implementation:
class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        # [maximum elevation along the path, row, col]
        minHeap = [[grid[0][0], 0, 0]]

        # Cells whose minimum time has been finalized.
        visit = set()

        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        while minHeap:
            t, r, c = heapq.heappop(minHeap)

            # Skip previously finalized cells.
            if (r, c) in visit:
                continue

            # Finalize the cell's minimum time.
            visit.add((r, c))

            # The first time we pop the destination, its time is optimal.
            if (r, c) == (ROWS - 1, COLS - 1):
                return t

            for dr, dc in directions:
                newR, newC = r + dr, c + dc

                # Skip out-of-bounds or finalized cells.
                if (
                    newR < 0 or newC < 0 or
                    newR >= ROWS or newC >= COLS or
                    (newR, newC) in visit
                ):
                    continue

                # Time is the maximum of the current path's time
                # and the elevation of the neighboring cell.
                newTime = max(t, grid[newR][newC])

                heapq.heappush(minHeap, [newTime, newR, newC])



# 5. Time & Space Complexity:
#
# Time complexity: O(R * C * log(R * C))
# - O(R * C) total heap pushes and pops
#   since each cell has at most 4 neighbors.
# - O(log(R * C)) per heap operation.
#
# Space complexity: O(R * C)
# - O(R * C) for the min-heap.
# - O(R * C) for the visited set.
#
# Where:
# R = number of rows.
# C = number of columns.
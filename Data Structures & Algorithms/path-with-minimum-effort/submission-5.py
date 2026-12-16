# 1. Problem
# Find a path from the top-left to the bottom-right cell that minimizes
# the maximum absolute height difference between consecutive cells.


# 2. Example
# heights = [[1, 2, 2],
#            [3, 8, 2],
#            [5, 3, 5]]
# Output: 2
# Path: 1 -> 3 -> 5 -> 3 -> 5


# 3. Approach
# Use modified Dijkstra's algorithm with a min-heap to always explore
# the cell with the smallest effort from the source.
#
# Unlike standard Dijkstra's, we minimize the maximum edge weight
# along the path rather than the sum of edge weights.
#
# The first time we pop a cell, we have found its minimum possible effort.


# 4. Implementation
class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        ROWS, COLS = len(heights), len(heights[0])


        # [maximum height difference along the path, row, col]
        minHeap = [[0, 0, 0]]


        # Cells whose minimum effort has been finalized.
        visit = set()


        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]


        while minHeap:
            diff, r, c = heapq.heappop(minHeap)


            if (r, c) in visit:
                continue


            # Mark visited on pop, not push, since a better path may exist.
            visit.add((r, c))


            # The first time we reach the destination, its effort is optimal.
            if (r, c) == (ROWS - 1, COLS - 1):
                return diff


            for dr, dc in directions:
                newR, newC = r + dr, c + dc


                # Skip out-of-bounds or finalized cells.
                if (
                    newR < 0 or newC < 0 or
                    newR >= ROWS or newC >= COLS or
                    (newR, newC) in visit
                ):
                    continue


                # Effort is the maximum of the current path effort
                # and the height difference of the new edge.
                newDiff = max(diff, abs(heights[r][c] - heights[newR][newC]))


                heapq.heappush(minHeap, [newDiff, newR, newC])


        # return 0




# 5. Time & Space Complexity
#
# Time complexity: O(R * C * log(R * C))
# - O(R * C) total heap pushes and pops (at most 4 neighbors per cell).
# - O(log(R * C)) per heap operation.
#
# Space complexity: O(R * C)
# - O(R * C) for the min-heap.
# - O(R * C) for the visited set.
#
# Where:
# R = number of rows.
# C = number of columns.

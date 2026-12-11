# 1. Problem:
# Given a grid of empty cells (0), fresh oranges (1), and
# rotten oranges (2), return the minimum minutes needed
# to rot all fresh oranges. Return -1 if impossible.

# 2. Example:
# Input:  [[2,1,1],
#          [1,1,0],
#          [0,1,1]]
# Output: 4

# 3. Approach (Multi-source BFS):
# - Start BFS from all rotten oranges simultaneously.
# - Use a queue to simulate the spread of rot level by level.
# - Each BFS level represents one minute.
# - Track the number of remaining fresh oranges.
# - Mark oranges as rotten when adding them to the queue
#   to prevent duplicate visits without a visited set.

# 4. Implementation:
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        q = collections.deque()
        fresh = 0
        time = 0

        # Count fresh oranges and enqueue all rotten oranges
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    q.append((r, c))

        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        while q and fresh > 0:
            length = len(q)

            # Process one BFS level (one minute)
            for _ in range(length):
                r, c = q.popleft()

                for dr, dc in directions:
                    row, col = r + dr, c + dc

                    # Only spread rot to valid fresh oranges
                    if (row in range(len(grid))
                        and col in range(len(grid[0]))
                        and grid[row][col] == 1
                    ):
                        grid[row][col] = 2
                        q.append((row, col))
                        fresh -= 1

            time += 1

        # If fresh oranges remain, they are unreachable
        return time if fresh == 0 else -1

# 5. Time & Space Complexity:
# Time:  O(R * C) - each cell is processed at most once.
# Space: O(R * C) - queue can hold up to R * C cells.
# R = number of rows, C = number of columns.
# 1. Problem:
# Given a grid containing treasures (0), walls (-1), and empty
# rooms (INF), fill each empty room with its distance to the
# nearest treasure. Unreachable rooms remain INF.

# 2. Example:
# Input:  [[INF, -1, 0],
#          [INF, INF, INF],
#          [0,   -1, INF]]
#
# Output: [[2, -1, 0],
#          [1,  2, 1],
#          [0, -1, 2]]

# 3. Approach (Multi-source BFS):
# - Start BFS from all treasures simultaneously.
# - Use a queue to explore cells level by level.
# - Use a hash set to prevent revisiting cells.
# - Since BFS explores in increasing order of distance,
#   the first time we reach a cell is its shortest distance
#   to any treasure.
# - This avoids running a separate BFS from every empty room.

# 4. Implementation:
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])
        visit = set()
        q = deque()

        # Initialize BFS with all treasures
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    q.append([r, c])
                    visit.add((r, c))

        dist = 0

        directions = [
            [0,1],
            [1,0],
            [-1,0],
            [0,-1],
        ]
        while q:
            # All cells in the current level have the same distance
            for _ in range(len(q)):
                r, c = q.popleft()
                grid[r][c] = dist 

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    # Skip out-of-bounds, visited cells, and walls
                    if (nr < 0 or nr >= ROWS
                        or nc < 0 or nc >= COLS or
                        (nr, nc) in visit or grid[nr][nc] == -1
                    ):
                        continue
                    visit.add((nr, nc))
                    q.append([nr, nc])


            dist += 1

# 5. Time & Space Complexity:
# Time:  O(R * C) - each cell is processed at most once.
# Space: O(R * C) - queue and visited set.
# R = number of rows, C = number of columns.
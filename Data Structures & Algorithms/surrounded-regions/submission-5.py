# 1. Problem:
# Given a board containing "X" and "O", capture all regions
# of "O" that are completely surrounded by "X".
# Any "O" connected to a border cannot be captured.
# Modify the board in place.

# 2. Example:
# Input:  [["X","X","X","X"],
#          ["X","O","O","X"],
#          ["X","X","O","X"],
#          ["X","O","X","X"]]
#
# Output: [["X","X","X","X"],
#          ["X","X","X","X"],
#          ["X","X","X","X"],
#          ["X","O","X","X"]]

# 3. Approach (DFS + In-place Marking):
# - Instead of identifying surrounded regions directly,
#   identify regions that cannot be captured.
# - Start DFS from every border cell containing "O".
# - Mark all connected "O" cells as "T" (temporarily safe).
# - Use the board itself to track visited cells.
# - Convert remaining "O" cells to "X" and restore "T" to "O".

# 4. Implementation:
class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])

        def markSafe(r, c):
            # Skip out-of-bounds and non-"O" cells
            if (r < 0 or c < 0 or r == ROWS or
                c == COLS or board[r][c] != "O"
            ):
                return

            # Mark as safe and prevent revisiting
            board[r][c] = "T"

            markSafe(r + 1, c)
            markSafe(r - 1, c)
            markSafe(r, c + 1)
            markSafe(r, c - 1)

        # Explore regions connected to the left and right borders
        for r in range(ROWS):
            if board[r][0] == "O":
                markSafe(r, 0)
            if board[r][COLS - 1] == "O":
                markSafe(r, COLS - 1)

        # Explore regions connected to the top and bottom borders
        for c in range(COLS):
            if board[0][c] == "O":
                markSafe(0, c)
            if board[ROWS - 1][c] == "O":
                markSafe(ROWS - 1, c)

        # Capture surrounded regions and restore safe regions
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "T":
                    board[r][c] = "O"

# 5. Time & Space Complexity:
# Time: O(R * C)
# - Border traversal: O(R + C).
# - DFS successfully explores each cell at most once.
# - Each exploration generates 4 neighboring DFS calls,
#   including calls that immediately return.
# - Final grid traversal: O(R * C).
# Total: O(R + C + 4 * R * C + R * C) = O(R * C).

# Space: O(R * C)
# - DFS recursion stack can contain R * C cells.
# - No additional visited set is needed.

# R = number of rows, C = number of columns.
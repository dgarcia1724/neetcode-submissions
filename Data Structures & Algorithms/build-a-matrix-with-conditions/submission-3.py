# 2392. Build a Matrix With Conditions

# 1. Problem

# Given an integer k and two arrays, rowConditions and colConditions,
# construct a k x k matrix containing every number from 1 to k
# exactly once. All remaining cells must contain 0.
#
# - rowConditions: [above, below]
#   The number above must appear in a strictly higher row than below.
#
# - colConditions: [left, right]
#   The number left must appear in a strictly earlier column than right.
#
# Return any matrix that satisfies all conditions.
# If no valid matrix exists, return [].


# 2. Example

# k = 3
# rowConditions = [[1, 2], [3, 2]]
# colConditions = [[2, 1], [3, 2]]
#
# Valid row_order = [3, 1, 2]
# Valid col_order = [3, 2, 1]
#
# Output:
# [
#     [3, 0, 0],
#     [0, 0, 1],
#     [0, 2, 0]
# ]
#
# Row conditions:
# - 1 appears above 2.
# - 3 appears above 2.
#
# Column conditions:
# - 2 appears to the left of 1.
# - 3 appears to the left of 2.


# 3. Approach

# Model the row and column conditions as two independent
# directed graphs.
#
# Use DFS-based topological sorting to obtain a valid ordering
# for each graph.
#
# Use two hash sets for cycle detection:
# - visiting: nodes currently in the DFS path.
# - finished: nodes that have been completely processed.
#
# - If either graph contains a cycle, no valid matrix exists.
# - Otherwise, map each number to its corresponding row and
#   column index based on the two topological orderings.
# - Initialize a k x k matrix with zeros.
# - Place each number at its corresponding row and column index.


# 4. Implementation

class Solution:
    def buildMatrix(self, k: int, rowConditions: List[List[int]], colConditions: List[List[int]]) -> List[List[int]]:

        def dfs(src, adj, visiting, finished, order):
            # Revisiting a node in the current DFS path
            # means we've detected a cycle.
            if src in visiting:
                return False

            # If we've already completely processed this node,
            # we don't need to explore it again.
            if src in finished:
                return True

            visiting.add(src)

            # Recursively explore all outgoing neighbors.
            # If any recursive call detects a cycle, propagate False.
            for nei in adj[src]:
                if not dfs(nei, adj, visiting, finished, order):
                    return False

            # After exploring all outgoing neighbors,
            # transition the node from visiting to finished.
            visiting.remove(src)
            finished.add(src)

            # Append the node in postorder, ensuring all of its
            # outgoing neighbors are added before it.
            order.append(src)
            return True

        def topo_sort(edges):
            # Build an adjacency list representing the directed graph.
            adj = defaultdict(list)
            for src, dst in edges:
                adj[src].append(dst)

            # visiting tracks nodes in the current DFS path.
            # finished tracks completely processed nodes.
            visiting, finished = set(), set()
            order = []

            # Start DFS from every unfinished vertex to ensure
            # we process disconnected components and isolated vertices.
            for src in range(1, k + 1):
                # if src not in finished:
                if not dfs(src, adj, visiting, finished, order):
                    return []

            # Reverse the postorder to obtain a valid topological
            # ordering, where every source precedes its destination.
            return order[::-1]

        # 1. Obtain a valid topological ordering for the rows.
        row_order = topo_sort(rowConditions)

        # If the row graph contains a cycle, no valid matrix exists.
        if not row_order: return []

        # 2. Obtain a valid topological ordering for the columns.
        col_order = topo_sort(colConditions)

        # If the column graph contains a cycle, no valid matrix exists.
        if not col_order: return []

        # 3. Map each number to its corresponding row and column index.
        val_to_row = {num: i for i, num in enumerate(row_order)}
        val_to_col = {num: i for i, num in enumerate(col_order)}

        # 4. Initialize a k x k matrix with zeros.
        res = [[0] * k for _ in range(k)]

        # 5. Place each number at its corresponding row and column
        # index, satisfying both sets of ordering constraints.
        for num in range(1, k + 1):
            r, c = val_to_row[num], val_to_col[num]
            res[r][c] = num

        return res


# 5. Time & Space Complexity
#
# Time complexity: O(k² + R + C)
# - O(k + R) to topologically sort the row graph.
# - O(k + C) to topologically sort the column graph.
# - O(k) to construct the row and column mappings.
# - O(k²) to initialize the result matrix.
# - O(k) to place each number in the matrix.
# - Therefore, the overall time complexity is O(k² + R + C).
#
# Space complexity: O(k² + R + C)
# - O(k + R) for the row adjacency list.
# - O(k + C) for the column adjacency list.
# - O(k) for the visiting and finished hash sets.
# - O(k) for the recursive call stack in the worst case.
# - O(k) for the topological orderings.
# - O(k) for the row and column mappings.
# - O(k²) for the result matrix.
#
# Auxiliary space: O(k + R + C), excluding the output matrix.
#
# Where:
# k = number of vertices (numbers from 1 to k).
# R = number of row conditions (edges in the row graph).
# C = number of column conditions (edges in the column graph).
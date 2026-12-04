# 1. Problem
# Given equations representing division relationships, evaluate each query.
# Return -1.0 if the result cannot be determined.

# 2. Example
# equations = [["a", "b"], ["b", "c"]]
# values = [2.0, 3.0]
# queries = [["a", "c"], ["c", "a"], ["a", "x"]]
# Output: [6.0, 0.16667, -1.0]

# 3. Approach
# Model the equations as a bidirectional weighted graph.
# If a / b = 2, then b / a = 1 / 2.
#
# Use BFS to find a path from the source to the target,
# multiplying the edge weights along the path.
#
# a / c = (a / b) * (b / c) = 2 * 3 = 6

# 4. Implementation
class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        # Map each variable to a list of (neighbor, division ratio).
        adj = collections.defaultdict(list)

        # Build a bidirectional weighted graph with reciprocal weights.
        for i, eq in enumerate(equations):
            a, b = eq
            adj[a].append((b, values[i]))
            adj[b].append((a, 1 / values[i]))

        def bfs(src, target):
            # Return -1 if either variable is unknown.
            if src not in adj or target not in adj:
                return -1

            # Queue stores (node, cumulative division ratio from source).
            q, visit = deque([(src, 1)]), set()
            visit.add(src)

            while q:
                node, w = q.popleft()

                # Return the accumulated ratio upon reaching the target.
                if node == target:
                    return w

                for nei, weight in adj[node]:
                    if nei not in visit:
                        # Multiply by the next edge's division ratio.
                        q.append((nei, w * weight))

                        # Mark visited on enqueue to prevent duplicate visits.
                        visit.add(nei)

            # No path exists from src to target.
            return -1

        # Evaluate each query independently.
        return [bfs(q[0], q[1]) for q in queries]


# 5. Time & Space Complexity
#
# Time complexity: O(E + Q * (V + E))
# - O(E) to build the graph.
# - O(V + E) per BFS query.
# - Q total queries.
#
# Space complexity: O(V + E)
# - O(V + E) for the adjacency list.
# - O(V) for the queue.
# - O(V) for the visited set.
# - Excludes the output array.
#
# Where:
# V = number of unique variables (vertices).
# E = number of equations (each creates two directed edges).
# Q = number of queries.
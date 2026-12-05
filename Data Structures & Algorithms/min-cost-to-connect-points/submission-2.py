# 1. Problem
# Connect all points with the minimum total cost such that there is
# exactly one simple path between any two points.
# The cost between two points is their Manhattan distance.

# 2. Example
# points = [[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]
# Output: 20

# 3. Approach
# Use Kruskal's algorithm to build a minimum spanning tree (MST).
# Sort all edges by weight and greedily select the cheapest edges
# that do not create a cycle.
# Use Union Find with path compression and union by size to
# efficiently detect cycles and merge connected components.

# 4. Implementation
class UnionFind:
    def __init__(self, n):
        self.Parent = [i for i in range(n)]
        self.Size = [1] * n

    def find(self, node):
        # Path compression: connect nodes directly to their root.
        if self.Parent[node] != node:
            self.Parent[node] = self.find(self.Parent[node])
        return self.Parent[node]

    def union(self, u, v):
        pu = self.find(u)
        pv = self.find(v)

        # Same root means adding this edge would create a cycle.
        if pu == pv:
            return False

        # Union by size: attach the smaller component to the larger one.
        if self.Size[pu] < self.Size[pv]:
            pu, pv = pv, pu

        self.Size[pu] += self.Size[pv]
        self.Parent[pv] = pu
        return True


class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n = len(points)
        uf = UnionFind(n)
        edges = []

        # Generate all possible edges with their Manhattan distances.
        for i in range(n):
            x1, y1 = points[i]
            for j in range(i + 1, n):
                x2, y2 = points[j]
                dist = abs(x1 - x2) + abs(y1 - y2)
                edges.append((dist, i, j))

        # Process edges in ascending order of weight.
        edges.sort()

        res = 0
        for dist, u, v in edges:
            # Only include edges that connect different components.
            if uf.union(u, v):
                res += dist

        return res


# 5. Time & Space Complexity
#
# Time complexity: O(n² log n)
# - O(n²) to generate all possible edges.
# - O(n² log n) to sort the edges.
# - O(n² * α(n)) for Union Find operations.
#
# Space complexity: O(n²)
# - O(n²) for the edges list.
# - O(n) for Union Find.
#
# Where:
# n = number of points.
# α(n) = inverse Ackermann function (practically constant).
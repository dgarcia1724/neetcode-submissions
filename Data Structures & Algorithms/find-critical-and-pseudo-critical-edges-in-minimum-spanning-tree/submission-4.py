# 1489. Find Critical and Pseudo-Critical Edges in MST

# 1. Problem
# Return the original indices of all critical and pseudo-critical edges.
# - Critical: an edge that appears in every MST.
# - Pseudo-critical: an edge that appears in some but not all MSTs.


# 2. Example
# n = 5
# edges = [[0,1,1],[1,2,1],[2,3,2],[0,3,2],
#          [0,4,3],[3,4,3],[1,4,6]]
# Output: [[0,1],[2,3,4,5]]


# 3. Approach
# Use Kruskal's algorithm to calculate the original MST weight.
#
# For each edge:
# - Exclude the edge. If the MST weight increases or the graph
#   becomes disconnected, the edge is critical.
# - Otherwise, force the inclusion of the edge. If the MST weight
#   remains unchanged, the edge is pseudo-critical.


# 4. Implementation

class UnionFind:
    def __init__(self, n):
        self.par = [i for i in range(n)]
        self.size = [1] * n
        self.components = n

    def find(self, v1):
        # Path halving: point each node to its grandparent
        # to flatten the tree while finding its root.
        while v1 != self.par[v1]:
            self.par[v1] = self.par[self.par[v1]]
            v1 = self.par[v1]
        return v1

    def union(self, v1, v2):
        p1, p2 = self.find(v1), self.find(v2)

        # Same root means adding this edge would create a cycle.
        if p1 == p2:
            return False

        # Union by size: attach the smaller component to the larger one.
        if self.size[p1] < self.size[p2]:
            p1, p2 = p2, p1

        self.size[p1] += self.size[p2]
        self.par[p2] = p1

        # Successfully merging two components reduces
        # the number of connected components by one.
        self.components -= 1
        return True


class Solution:
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: List[List[int]]) -> List[List[int]]:

        # Preserve each edge's original index before sorting.
        for i, e in enumerate(edges):
            e.append(i)  # [v1, v2, weight, original_index]

        # Sort edges by weight to apply Kruskal's algorithm.
        edges.sort(key=lambda e: e[2])

        # 1. Calculate the original MST weight.
        mst_weight = 0
        uf = UnionFind(n)

        for v1, v2, w, i in edges:
            # Only include edges that connect different components.
            if uf.union(v1, v2):
                mst_weight += w

        critical, pseudo = [], []

        for n1, n2, e_weight, i in edges:

            # 2. Construct an MST while excluding the current edge.
            weight = 0
            uf = UnionFind(n)

            for v1, v2, w, j in edges:
                # Skip the current edge 
                if i == j:
                    continue
                # avoid cycles.
                if uf.union(v1, v2):
                    weight += w

            # If more than one component remains, the graph is disconnected.
            #
            # If the graph becomes disconnected or the MST weight
            # increases, the current edge must appear in every MST.
            if uf.components != 1 or weight > mst_weight:
                critical.append(i)
                continue

            # 3. Construct an MST while forcing the inclusion
            # of the current edge.
            uf = UnionFind(n)
            uf.union(n1, n2)
            weight = e_weight

            # Apply Kruskal's algorithm to the remaining edges.
            # Union Find automatically rejects the already included edge.
            for v1, v2, w, j in edges:
                if uf.union(v1, v2):
                    weight += w

            # If forcing the inclusion of this edge produces the
            # original MST weight, the edge is pseudo-critical.
            if weight == mst_weight:
                pseudo.append(i)

        return [critical, pseudo]


# 5. Time & Space Complexity
#
# Time complexity: O(E² * α(V))
# - O(E log E) to sort the edges.
# - O(V + E * α(V)) for each MST construction.
# - O(1) to check whether the graph is fully connected.
# - For each edge, we construct at most two MSTs.
# - Since the graph is connected, V <= E + 1.
# - Therefore, the overall time complexity is O(E² * α(V)).
#
# Space complexity: O(V + E)
# - O(V) for the parent and size arrays.
# - O(E) auxiliary space for Python's sorting algorithm.
# - O(1) auxiliary space for the iterative find function.
# - O(1) space for the component counter.
#
# Where:
# V = number of vertices.
# E = number of edges.
# α(V) = inverse Ackermann function (practically constant).
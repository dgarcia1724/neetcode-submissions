# 1489. Find Critical and Pseudo-Critical Edges in MST

# 1. Problem
# - Critical edges: edges that appear in every MST.
# - Pseudo-critical edges: edges that appear in some but not all MSTs.


# 2. Example
# n = 5
# edges = [[0,1,1],[1,2,1],[2,3,2],[0,3,2],
#          [0,4,3],[3,4,3],[1,4,6]]
# Output: [[0,1],[2,3,4,5]]
# --- 💓💓💓We're simply storing the original index of each edge in the corresponding array.💓💓💓
# --- [ [critical],  [pseudo-critical]  ]


# 3. Approach
# Use Kruskal's algorithm to calculate the original MST weight.
#
# For each edge:
# - Exclude the edge. If the MST weight increases or the graph
#   becomes disconnected, the edge is critical.
# - Otherwise, force the inclusion of the edge. If the MST weight
#   remains unchanged, the edge is pseudo-critical.
#
# Use Union Find with path compression and union by size to
# efficiently detect cycles and merge connected components.


# 4. Implementation

class UnionFind:
    def __init__(self, n):
        self.Parent = [i for i in range(n)]
        self.Size = [1] * n
        self.components = n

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
        self.components -= 1
        return True


class Solution:
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: List[List[int]]) -> List[List[int]]:

        # Store the weight first for lexicographical sorting
        # and preserve each edge's original index.
        edgeList = []
        for i, (u, v, w) in enumerate(edges):
            edgeList.append((w, u, v, i))

        # Process edges in ascending order of weight.
        edgeList.sort()

        # Reusable helper function to construct an MST.
        def findMST(exclude=-1, include=-1):
            uf = UnionFind(n)
            res = 0

            # Force the inclusion of the specified edge.
            if include != -1:
                u, v, w = edges[include]
                uf.union(u, v)
                res += w

            for w, u, v, i in edgeList:

                # Skip the excluded edge.
                if i == exclude:
                    continue

                # Only include edges that connect different components.
                # This prevents cycles.
                if uf.union(u, v):
                    res += w

            # If the graph is disconnected, no spanning tree exists.
            if uf.components != 1:
                return float("inf")

            return res

        # Calculate the original MST weight.
        mstWeight = findMST()
        critical, pseudo = [], []

        for w, u, v, i in edgeList:

            # If excluding this edge increases the MST weight
            # or disconnects the graph, it is critical.
            if findMST(exclude=i) > mstWeight:
                critical.append(i)

            # Otherwise, if forcing its inclusion produces the
            # original MST weight, it is pseudo-critical.
            elif findMST(include=i) == mstWeight:
                pseudo.append(i)

        return [critical, pseudo]


# 5. Time & Space Complexity
#
# Time complexity: O(E² * α(V))
# - O(E) to construct the edges list.
# - O(E log E) to sort the edges.
# - O(V + E * α(V)) for each MST construction.
# - For each edge, we construct at most two MSTs.
# - Since the graph is connected, V <= E + 1.
# - Therefore, the overall time complexity is O(E² * α(V)).
#
# Space complexity: O(V + E)
# - O(E) for the edges list.
# - O(V) for Union Find.
# - O(log V) for the recursive call stack.
#
# Where:
# V = number of vertices.
# E = number of edges.
# α(V) = inverse Ackermann function (practically constant).
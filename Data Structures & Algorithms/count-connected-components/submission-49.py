# 1. Problem:
# Given n nodes and a list of undirected edges,
# return the number of connected components.

# 2. Example:
# Input: n = 5, edges = [[0,1],[1,2],[3,4]]
# Output: 2
# Components: {0,1,2}, {3,4}

# 3. Approach (Union Find):
# - Initially, each node is its own connected component.
# - For each edge, merge the components of its two nodes.
# - Decrement the component count after each successful union.
# - Use path compression and union by size to optimize operations.

# 4. Implementation:
class UnionFind:
    def __init__(self, n):
        self.parents = [i for i in range(n)]
        self.size = [1 for i in range(n)]
        self.components = n

    def find(self, x):
        # Path compression: point each visited node directly to its root
        if x != self.parents[x]:
            self.parents[x] = self.find(self.parents[x])
        return self.parents[x]

    def union(self, u, v):
        rootU = self.find(u)
        rootV = self.find(v)

        # Already in the same component
        if rootU == rootV:
            return False

        # Union by size: attach the smaller tree to the larger tree
        if self.size[rootU] < self.size[rootV]:
            rootU, rootV = rootV, rootU

        self.size[rootU] += self.size[rootV]
        self.parents[rootV] = rootU

        # Two components become one
        self.components -= 1
        return True


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        uf = UnionFind(n)

        for n1, n2 in edges:
            uf.union(n1, n2)

        return uf.components


# 5. Time & Space Complexity:
# Time: O(V + E * α(V)) ≈ O(V + E)
# - O(V) to initialize Union Find.
# - O(α(V)) amortized time per union.
# - α(V) is the inverse Ackermann function, which grows
#   extremely slowly and is effectively constant in practice.

# Space: O(V)
# - Parent and size arrays.
# - O(log V) worst-case recursive call stack.
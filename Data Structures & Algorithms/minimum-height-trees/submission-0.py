# 1. Problem
# Given an undirected tree with n nodes, return all nodes
# that produce the minimum tree height when chosen as the root.


# 2. Example
# Input: n = 4, edges = [[1,0], [1,2], [1,3]]
# Output: [1]
#
#       0
#       |
#   2 - 1 - 3
#
# Removing leaves 0, 2, and 3 leaves node 1 as the center.


# 3. Approach: Topological Sorting (BFS Leaf Trimming)
# - The minimum height tree roots are the centers of the tree.
# - Build an adjacency list and track each node's degree.
# - Start BFS from all leaves (nodes with degree 1).
# - Remove leaves layer by layer, working toward the center.

# - Stop when 1 or 2 nodes remain, since a tree has at most
#   two centers.
#---------Bc, odd or even nodes. leaf-root-leaf OR leaf-root-root-leaf


# 4. Implementation
class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if n == 1:
            return [0]

        # Build an undirected adjacency list.
        adj = defaultdict(list)
        for n1, n2 in edges:
            adj[n1].append(n2)
            adj[n2].append(n1)

        edge_cnt = {}     # Node -> remaining degree.
        leaves = deque()  # Current layer of leaf nodes.

        # Initialize the queue with all leaves (degree 1).
        for src, neighbors in adj.items():
            edge_cnt[src] = len(neighbors)
            if len(neighbors) == 1:
                leaves.append(src)

        while leaves:
            # The remaining 1 or 2 nodes are the tree centers.
            if n <= 2:
                return list(leaves)

            # Remove one entire layer of leaves.
            for _ in range(len(leaves)):
                node = leaves.popleft()
                n -= 1

                # Removing a leaf reduces its neighbor's degree.
                for nei in adj[node]:
                    edge_cnt[nei] -= 1

                    # Add newly formed leaves for the next layer.
                    if edge_cnt[nei] == 1:
                        leaves.append(nei)


# 5. Time & Space Complexity
# n = number of nodes, E = number of edges.
# Since this is a tree, E = n - 1.
#
# Time: O(n)
# - Build adjacency list: O(n + E)
# - BFS leaf trimming: O(n + E)
#
# Space: O(n)
# - Adjacency list, degree hashmap, and BFS queue.
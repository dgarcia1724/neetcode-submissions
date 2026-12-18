# 1. Problem
# Find the minimum total cost to connect all points.
# The cost of connecting two points is their Manhattan distance.

# 2. Example
# Input: points = [[0,0],[2,2],[3,10],[5,2],[7,0]]
# Output: 20

# 3. Approach
# Since we want to connect all vertices while minimizing the total
# edge weight, this is a minimum spanning tree (MST) problem.
#
# I'll use Prim's algorithm with a min heap.
# Starting from any vertex, I'll repeatedly choose the cheapest
# edge that connects a visited vertex to an unvisited vertex.

# 4. Implementation
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        N = len(points)

        # Build an undirected, weighted adjacency list.
        adj = collections.defaultdict(list)

        # Generate all possible edges with their Manhattan distances.
        for i in range(N):
            x1, y1 = points[i]
            for j in range(i + 1, N):
                x2, y2 = points[j]
                dist = abs(x1 - x2) + abs(y1 - y2)
                adj[i].append([dist, j])
                adj[j].append([dist, i])

        res = 0
        visit = set()

        # Start at vertex 0 with an initial cost of 0.
        # (edge weight, vertex)
        minH = [[0, 0]]

        while len(visit) < N:
            cost, i = heapq.heappop(minH)

            # Skip already connected vertices to avoid cycles.
            if i in visit:
                continue

            # Add the cheapest edge to our minimum spanning tree.
            res += cost
            visit.add(i)

            for neiCost, nei in adj[i]:
                if nei not in visit:
                    # ❤️ HEART OF THE PROBLEM
                    # Unlike Dijkstra's, Prim's uses individual edge
                    # weights rather than cumulative path weights.
                    # We want the cheapest additional edge to grow our tree.
                    heapq.heappush(minH, [neiCost, nei])

        return res


# 5. Time & Space Complexity
# Time complexity: O(n² log n)
# - O(n²) to generate all possible edges.
# - O(n²) to examine all edges.
# - O(n²) heap operations, each taking O(log(n²)) = O(log n).
#
# Space complexity: O(n²)
# - O(n²) for the adjacency list.
# - O(n²) for the min heap in the worst case.
# - O(n) for the visited set.
#
# Where:
# n = number of points (vertices).
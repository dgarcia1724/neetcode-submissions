# 1. Problem
# Given a list of airline tickets [source, destination], reconstruct
# an itinerary starting at "JFK" that uses every ticket exactly once.
# If multiple valid itineraries exist, return the lexicographically smallest one.


# 2. Example
# Input: tickets = [["JFK", "KUL"], ["JFK", "NRT"], ["NRT", "JFK"]]
# Output: ["JFK", "NRT", "JFK", "KUL"]


# 3. Approach
# I'll model airports as vertices and tickets as directed edges.
# Since we need to use every edge exactly once, this is an Eulerian path problem.
#
# I'll use Hierholzer's algorithm, which uses postorder DFS.
# Unlike traditional backtracking, we permanently consume each edge
# without needing to restore it.
#
# I'll sort the tickets in reverse lexicographical order so that
# popping from the end gives us the smallest available destination in O(1).
#
# By appending each airport after exploring all its outgoing edges,
# we construct the itinerary in reverse order.
# Finally, we'll reverse the result to obtain the correct itinerary.


# 4. Implementation
class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        # Adjacency list: {source: list of destinations}.
        adj = defaultdict(list)

        # Reverse sort so we can pop the smallest destination in O(1).
        tickets.sort(reverse=True)
        for src, dst in tickets:
            adj[src].append(dst)

        res = []

        def dfs(src):
            # Explore and permanently consume every outgoing edge.
            while adj[src]:
                dst = adj[src].pop()
                # All recursive calls share the same adjacency list.
                # By permanently removing edges, deeper recursive calls can consume
                # the remaining outgoing edges of previously visited vertices.
                # This guarantees that each edge is traversed exactly once.
                dfs(dst)

            # Postorder DFS: append only after exhausting outgoing edges.
            res.append(src)

        # The itinerary must start at JFK.
        dfs("JFK")

        # Reverse the postorder result to obtain the valid itinerary.
        return res[::-1]


# 5. Time & Space Complexity
#
# Time complexity: O(E log E)
# - O(E log E) to sort the tickets.
# - O(E) to build the adjacency list.
# - O(E) for DFS, since each edge is processed exactly once.
# - O(E) to reverse the result.
#
# Space complexity: O(E)
# - O(E) for the sorted copy of the tickets.
# - O(E) for the adjacency list.
# - O(E) for the recursion stack in the worst case.
# - O(E) for the result.
#
# Where:
# E = number of edges (tickets).
# V = number of vertices (airports).
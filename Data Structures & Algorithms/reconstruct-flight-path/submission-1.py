# 1. Problem
# Reconstruct the lexicographically smallest itinerary starting at "JFK"
# that uses every ticket exactly once.


# 2. Example
# Input: tickets = [["HOU","JFK"],["SEA","JFK"],["JFK","SEA"],["JFK","HOU"]]
# Output: ["JFK","HOU","JFK","SEA","JFK"]


# 3. Approach
# Since we must use every edge exactly once, this is an Eulerian path problem.
# I'll use Hierholzer's algorithm (postorder DFS).
#
# Unlike traditional backtracking, reaching a premature dead end isn't a failure.
# We construct the itinerary backward instead of undoing our choices.
# A valid Eulerian path is guaranteed to exist.


# 4. Implementation
class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        # Adjacency list: {source: list of destinations}.
        adj = defaultdict(list)

        # Reverse sort to pop the lexicographically smallest destination in O(1).
        tickets.sort(reverse=True)
        for src, dst in tickets:
            adj[src].append(dst)

        res = []

        def dfs(src):
            # All recursive calls share the same adjacency list.
            # Deeper calls may consume the remaining edges of earlier calls.
            while adj[src]:
                dst = adj[src].pop()
                dfs(dst)

            # Postorder DFS: append only after exhausting all outgoing edges.
            res.append(src)

        dfs("JFK")

        # Reverse the postorder result to obtain the correct itinerary.
        return res[::-1]


# 5. Time & Space Complexity
#
# Time complexity: O(E log E)
# - O(E log E) to sort the tickets.
# - O(E) to build the adjacency list.
# - O(E) for DFS, since each edge is permanently removed exactly once.
# - O(E) to reverse the result.
#
# Space complexity: O(E)
# - O(E) for the adjacency list.
# - O(E) for the recursion stack in the worst case.
# - O(E) for the result.
# - O(E) worst-case auxiliary space for Python's sorting algorithm.
#
# Where:
# E = number of edges (tickets).
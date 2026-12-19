# 1. Problem
# Given a list of words sorted lexicographically in a foreign language,
# determine a valid ordering of its characters.
# Return an empty string if no valid ordering exists.


# 2. Example
# Input: words = ["wrt", "wrf", "er", "ett", "rftt"]
# Output: "wertf"
#
# Character dependencies:
# t -> f
# w -> e
# r -> t
# e -> r


# 3. Approach
# Since characters have ordering dependencies, I'll model this
# as a directed graph and perform topological sorting using DFS.
#
# I'll also detect cycles because a cycle represents conflicting
# ordering constraints, making a valid ordering impossible.


# 4. Implementation
class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        # Initialize every unique character as a vertex.
        adj = {}
        for w in words:
            for c in w:
                adj[c] = set()


        # Compare adjacent words to determine character ordering.
        for i in range(len(words) - 1):
            w1, w2 = words[i], words[i + 1]
            minLen = min(len(w1), len(w2))

            # Invalid ordering if a longer word appears before its prefix.
            if len(w1) > len(w2) and w1[:minLen] == w2[:minLen]:
                return ""

            for j in range(minLen):
                # 💓💓 HEART OF THE PROBLEM 💓💓
                # The first differing character determines the relative
                # ordering of two adjacent words.
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break

        # Three possible DFS states:
        # Not in visited: unvisited
        # True: currently visiting
        # False: fully processed
        visited = {}
        res = []

        def dfs(char):
            # Revisiting a character on the current DFS path
            # indicates a cycle.
            if char in visited:
                return visited[char]

            visited[char] = True

            for neighChar in adj[char]:
                if dfs(neighChar):
                    return True

            # Mark the character as fully processed.
            visited[char] = False

            # Append in postorder, after processing all outgoing neighbors.
            res.append(char)

        # Run DFS from every character to cover disconnected components.
        for char in adj:
            if dfs(char):
                return ""

        # Reverse postorder gives us a valid topological ordering.
        res.reverse()
        return "".join(res)


# 5. Time & Space Complexity
#
# Time complexity: O(C + V + E)
# - O(C) to initialize the graph and compare adjacent words.
# - O(V + E) for DFS, since each vertex and edge is processed once.
# - O(V) to reverse and join the result.
#
# Space complexity: O(V + E)
# - O(V + E) for the adjacency list.
# - O(V) for the visited hashmap.
# - O(V) for the recursion stack.
# - O(V) for the result.
# - O(V) for temporary prefix slices.
#
# Where:
# C = total number of characters across all words.
# V = number of unique characters (vertices).
# E = number of unique ordering constraints (directed edges).
#
# Note: Temporary prefix slices can actually require O(L) space,
# where L is the maximum word length.
# Therefore, including slicing, auxiliary space is O(V + E + L).
# 1. Problem
# Given a lexicographically sorted list of words in a foreign language,
# determine a valid ordering of its characters.
# Return an empty string if no valid ordering exists.


# 2. Example
# Input: words = ["wrt", "wrf", "er", "ett", "rftt"]
# Output: "wertf"


# 3. Approach
# I'll build a directed graph where each edge represents
# a character that must come before another character.
# Then, I'll use topological sorting with DFS to find a valid ordering.
# If we detect a cycle, the ordering is impossible.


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

            for j in range(len(w1)):
                # Invalid order if w2 is a shorter matching prefix.
                if j == len(w2):
                    return ""

                # 💓💓 HEART OF THE PROBLEM 💓💓
                # The first differing character determines
                # the relative ordering of two characters.
                if w1[j] != w2[j]:
                    adj[w1[j]].add(w2[j])
                    break

        visited = set()
        finished = set()
        res = []

        def dfs(char):
            # Revisiting a character on the current DFS path
            # indicates a cycle.
            if char in visited:
                return False

            # Skip already processed characters.
            if char in finished:
                return True

            visited.add(char)

            for neighChar in adj[char]:
                if not dfs(neighChar):
                    return False

            visited.remove(char)
            finished.add(char)

            # Append in postorder.
            res.append(char)
            return True

        # Run DFS from every character to cover all components.
        for char in adj:
            if not dfs(char):
                return ""

        # Reverse postorder gives us a valid topological ordering.
        res.reverse()
        return "".join(res)


# 5. Time & Space Complexity
#
# Time complexity: O(C + V + E)
# - O(C) to initialize vertices and compare adjacent words.
# - O(V + E) for DFS.
# - O(V) to reverse and join the result.
#
# Space complexity: O(V + E)
# - O(V + E) for the adjacency list.
# - O(V) for the visited and finished sets.
# - O(V) for the recursion stack and result.
#
# Where:
# C = total number of characters across all words.
# V = number of unique characters.
# E = number of unique directed edges.
#
# Since the alphabet is limited to 26 lowercase English letters,
# we can simplify the complexities to:
# Time: O(C)
# Space: O(1)
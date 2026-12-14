# 1. Problem:
# Given numCourses and a list of prerequisites, return a valid
# ordering in which all courses can be completed.
# A pair [crs, pre] means pre must be completed before crs.
# If a cycle exists, return an empty list.

# 2. Examples:
# Input: numCourses = 3, prerequisites = [[1, 0]]
# Output: [0, 1, 2]
#
# Input: numCourses = 3, prerequisites = [[0, 1], [1, 2], [2, 0]]
# Output: [] (circular dependency)

# 3. Approach (DFS + Topological Sort):
# - Build an adjacency list mapping each course to its prerequisites.
# - Use a visiting set to track courses on the current DFS path.
# - Encountering a course already in visiting indicates a cycle.
# - Use a finished set to prevent repeated exploration.
# - Append each course to the result only after all its
#   prerequisites have been completed (DFS postorder).
# - Run DFS from every course to handle disconnected components.

# 4. Implementation:
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # Build adjacency list: course -> prerequisites
        preMap = collections.defaultdict(list)
        for crs, pre in prerequisites:
            preMap[crs].append(pre)

        visiting = set()  # Courses on the current DFS path
        finished = set()  # Courses already completed
        res = []

        def dfs(crs):
            # Cycle detected
            if crs in visiting:
                return False

            # Already completed
            if crs in finished:
                return True

            visiting.add(crs)

            # Complete all prerequisites before the current course
            for pre in preMap[crs]:
                if not dfs(pre):
                    return False

            # Move course from visiting to finished
            visiting.remove(crs)
            finished.add(crs)

            # Append after all prerequisites are completed
            res.append(crs)
            return True

        # Check every course to handle disconnected components
        for c in range(numCourses):
            if not dfs(c):
                return []

        return res

# 5. Time & Space Complexity:
# Time: O(V + E)
# - Building the adjacency list: O(E).
# - DFS successfully explores each course at most once: O(V).
# - Each prerequisite edge is processed at most once: O(E).
# - The finished set prevents repeated exploration.
# - Subsequent DFS calls to finished courses return in O(1).
# Total: O(V + E).

# Space: O(V + E)
# - Adjacency list: O(V + E).
#   - Up to V keys and E total prerequisite entries in the lists.
# - Visiting set: O(V).
# - Finished set: O(V).
# - DFS recursion stack: O(V).
# - Result list: O(V).

# V = number of courses (vertices).
# E = number of prerequisites (directed edges).
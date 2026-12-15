# 1. Problem:
# Given a list of course prerequisites and queries [u, v],
# determine whether course u is a direct or indirect prerequisite
# of course v.
# The graph is guaranteed to be a directed acyclic graph (DAG).

# 2. Example:
# Input: numCourses = 3, prerequisites = [[0,1],[1,2]],
#        queries = [[0,2],[2,0],[0,1]]
# Output: [True, False, True]
# Course 0 is an indirect prerequisite of course 2.

# 3. Approach (DFS + Memoization):
# - Build an adjacency list: course -> direct prerequisites.
# - Use DFS to compute all direct and indirect prerequisites
#   for each course.
# - Memoize each course's prerequisite set to avoid repeated DFS.
# - Use set union to combine prerequisite sets.
# - Answer each query with an O(1) average set lookup.

# 4. Implementation:
class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        # Build adjacency list: course -> direct prerequisites
        adj = defaultdict(list)
        for prereq, crs in prerequisites:
            adj[crs].append(prereq)

        # Course -> set of all direct and indirect prerequisites
        prereqMap = collections.defaultdict(set)

        def dfs(crs):
            if crs in prereqMap:
                return prereqMap[crs]
            # Only compute prerequisites if not already memoized
            for prereq in adj[crs]:
                prereqMap[crs] |= dfs(prereq)

            # Include itself so dependent courses inherit both
            # this course and all its prerequisites in one set union.
            #--- ⭐⭐⭐ Easy way to remember: A dependent depends on a dependency.⭐⭐⭐
            prereqMap[crs].add(crs)

            return prereqMap[crs]

        # Precompute prerequisite sets for every course
        for crs in range(numCourses):
            dfs(crs)

        # Answer each query using set membership
        res = []
        for u, v in queries:
            res.append(u in prereqMap[v])

        return res


# 5. Time & Space Complexity:
# Time: O(V + E*V + Q)
# - Build adjacency list: O(E). 

# dfs 
# - Each course is fully explored once: O(V).
# - Each edge triggers a set union of up to V elements: O(V * E).  
# DFS Time Complexity: O(V + E*V)
#
# def dfs(crs):
#     if crs not in prereqMap:  # Memoization prevents repeated exploration
#         prereqMap[crs] = set()
#
#         for prereq in adj[crs]:  # E total iterations across all DFS calls
#             prereqMap[crs] |= dfs(prereq)  # O(V) per set union
#
#         prereqMap[crs].add(crs)
#
#     return prereqMap[crs]

# - Each query takes O(1) average time: O(Q).
 



# Space: O(V^2) excluding output
# - Adjacency list: O(V + E).
# - Prerequisite map: V sets, each containing up to V courses.
#   Total: O(V^2).
# - DFS recursion stack: O(V).
# - Result list: O(Q) if including output.

# V = number of courses (vertices).
# E = number of prerequisites (directed edges).
# Q = number of queries.
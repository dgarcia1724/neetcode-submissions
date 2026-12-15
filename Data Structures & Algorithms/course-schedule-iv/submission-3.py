class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        adj = collections.defaultdict(list)

        for pre, crs in prerequisites:
            adj[crs].append(pre)
        
        prereqMap = collections.defaultdict(set)

        def dfs(crs):
            if crs in prereqMap:
                return prereqMap[crs]
            
            for pre in adj[crs]:
                prereqMap[crs] |= dfs(pre)
            
            prereqMap[crs].add(crs)
            return prereqMap[crs]
        

        for crs in range(numCourses):
            dfs(crs)
        
        res = []
        for u, v in queries:
            res.append(u in prereqMap[v])
        return res

        
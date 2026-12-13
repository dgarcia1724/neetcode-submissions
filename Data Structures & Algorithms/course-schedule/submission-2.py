class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = collections.defaultdict(list)

        for crs, pre in prerequisites:
            adj[crs].append(pre)


        finished = set()
        visiting = set()

        def dfs(crs):
            if crs in finished:
                return True
            if crs in visiting:
                return False
            
            visiting.add(crs)
            
            for pre in adj[crs]:
                if not dfs(pre):
                    return False
            
            visiting.remove(crs)
            finished.add(crs)
            return True

        for crs in range(numCourses):
            if not dfs(crs):
                return False
        return True
            

            

        
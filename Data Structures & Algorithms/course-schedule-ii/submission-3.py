class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = collections.defaultdict(list)

        for crs, pre in prerequisites:
            adj[crs].append(pre)
        

        visiting = set()
        finished = set()
        res = []

        def dfs(crs):
            if crs in visiting:
                return False
            if crs in finished:
                return True
            
            visiting.add(crs)
            for pre in adj[crs]:
                if not dfs(pre):
                    return False
            
            visiting.remove(crs)
            finished.add(crs)
            res.append(crs)
            return True
        

        for crs in range(numCourses):
            if not dfs(crs):
                return []
        return res
            



        
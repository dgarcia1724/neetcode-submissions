class Solution:
    def buildMatrix(self, k: int, rowConditions: List[List[int]], colConditions: List[List[int]]) -> List[List[int]]:
        # 

        def dfs(node, adj, visited, finished, order):
            if node in finished:
                return True
            if node in visited:
                return []
            visited.add(node)
            for nei in adj[node]:
                if not dfs(nei, adj, visited, finished, order):
                    return []
            visited.remove(node)
            finished.add(node)
            order.append(node)
            return True

        def topoSort(edges):
            adj = collections.defaultdict(list)

            for n1, n2 in edges:
                adj[n1].append(n2)
            
            visited = set()
            finished = set()
            order = []

            for i in range(1, k+1):
                if not dfs(i, adj, visited, finished, order):
                    return []
            
            return order[::-1]
        
        # 
        rowOrder = topoSort(rowConditions)
        if not rowOrder:
            return []
        rowMapping = {} # num to index
        for i, num in enumerate(rowOrder):
            rowMapping[num] = i


        colOrder = topoSort(colConditions) 
        if not colOrder:
            return []
        colMapping = {} # num to index
        for i, num in enumerate(colOrder):
            colMapping[num] = i
        
        grid = [[0] * k for _ in range(k)]

        for k in range(1, k+1):
            r = rowMapping[k]
            c = colMapping[k]
            grid[r][c] = k
        
        return grid




            


        
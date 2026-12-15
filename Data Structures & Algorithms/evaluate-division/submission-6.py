class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        adj = collections.defaultdict(list)

        for i, eq in enumerate(equations):
            a,b = eq
            adj[a].append([b, values[i]])
            adj[b].append([a, 1/values[i]])
        

        

        def bfs(src, target):
            if src not in adj or target not in adj:
                return -1 

            q = collections.deque([(src, 1)])
            visited = set()
            visited.add(src)

            while q:
                node, weight = q.popleft()
                if node == target:
                    return weight
                for nei, w in adj[node]:
                    if nei not in visited:
                        visited.add(nei)
                        q.append([nei, weight * w ])
            return -1.0
        
        res = []
        for q in queries:
            res.append(bfs(q[0], q[1])) 
        return res

        




        
class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if n == 1:
            return [0]
        
        adj = collections.defaultdict(set)

        for n1, n2 in edges:
            adj[n1].add(n2)
            adj[n2].add(n1)
        
        leaves = collections.deque()

        for node in range(n):
            neighbors = len(adj[node])
            if neighbors == 1:
                leaves.append(node)
        
        while n > 2:
            n -= len(leaves)
            for i in range(len(leaves)):
                leaf = leaves.popleft()
                for nei in adj[leaf].copy():
                    adj[nei].remove(leaf)
                    adj[leaf].remove(nei)
                    if len(adj[nei]) == 1:
                        leaves.append(nei)
        


        return list(leaves)
        
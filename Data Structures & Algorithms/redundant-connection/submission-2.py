class UnionFind:
    def __init__(self, n):
        self.parents = [i for i in range(n+1)]
        self.size = [1] * (n+1)
    
    def find(self, node):
        if node != self.parents[node]:
            self.parents[node] = self.find(self.parents[node])
        return self.parents[node]
    
    def union(self, u,v):
        pu, pv = self.find(u), self.find(v)

        if pu == pv:
            return False
        
        if self.size[pu] < self.size[pv]:
            pu, pv = pv, pu
        
        self.size[pu] += self.size[pv]
        self.parents[pv] = pu
        return True

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        uf = UnionFind(len(edges))

        for n1, n2 in edges:
            if not uf.union(n1, n2):
                return [n1, n2]
        

        
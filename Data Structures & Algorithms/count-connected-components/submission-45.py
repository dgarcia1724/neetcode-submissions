class UnionFind:
    def __init__(self, n):
        self.components = n
        self.parents = [i for i in range(n)]
        self.size = [1] * n
    
    def find(self, node):
        if node != self.parents[node]:
            self.parents[node] = self.find(self.parents[node])
        return self.parents[node]
    
    def union(self, u, v):
        pu, pv = self.find(u), self.find(v)

        if pu == pv:
            return False
        self.components -= 1

        if self.size[pu] < self.size[pv]:
            pu, pv = pv, pu
        
        self.size[pu] += self.size[pv]
        self.parents[pv] = pu
        return True

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        uf = UnionFind(n)

        for n1, n2 in edges:
            uf.union(n1, n2)
        
        return uf.components


        
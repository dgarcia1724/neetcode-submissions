class UnionFind:
    def __init__(self, n):
        self.parents = [i for i in range(n+1)]
        self.size = [1 for i in range(n+1)]
        self.components = n
    
    def find(self, x):
        if x != self.parents[x]:
            self.parents[x] = self.find(self.parents[x])
        return self.parents[x]
    
    def union(self, u, v):
        rootU = self.find(u)
        rootV = self.find(v)

        if rootU == rootV:
            return False
        
        if self.size[rootU] < self.size[rootV]:
            rootU, rootV = rootV, rootU
        
        self.size[rootU] += self.size[rootV]
        self.parents[rootV] = rootU

        self.components -=1 
        return True

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        uf = UnionFind(n)
        for n1, n2 in edges:
            uf.union(n1, n2)
        return uf.components

        
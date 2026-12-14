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
        
        # get size of both 
        # make sure u is greater, just for simpler code (swap)
        if self.size[rootV] > self.size[rootU]:
            rootU, rootV = rootV, rootU
        # add to size of rootU
        self.size[rootU] += self.size[rootV]
        # make rootU parent
        self.parents[rootV] = rootU
        self.components -= 1
        #return true
        return True

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        uf = UnionFind(n)
        for n1, n2 in edges:
            if not uf.union(n1, n2):
                return False
        return uf.components == 1
        











        
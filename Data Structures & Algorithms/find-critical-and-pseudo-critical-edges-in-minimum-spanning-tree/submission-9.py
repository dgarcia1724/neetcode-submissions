class UnionFind:
    def __init__(self, n):
        self.parents = [i for i in range(n)]
        self.size = [1] * n
        self.components = n
    
    def find(self, x):
        if x != self.parents[x]:
            self.parents[x] = self.find(self.parents[x])
        return self.parents[x]
    def union(self, u, v):
        uRoot = self.find(u)
        vRoot = self.find(v)

        if uRoot == vRoot:
            return False
        
        if self.size[uRoot] < self.size[vRoot]:
            uRoot, vRoot = vRoot, uRoot
        
        self.parents[vRoot] = uRoot
        self.size[uRoot] += self.size[vRoot]
        self.components -= 1
        return True

class Solution:
    def findCriticalAndPseudoCriticalEdges(self, n: int, edges: List[List[int]]) -> List[List[int]]:
        # find mst weight 
        newEdges = []
        for i, (u, v, w) in enumerate(edges):
            newEdges.append([w, u, v, i])
        
        newEdges.sort(key = lambda x : x[0])

        uf = UnionFind(n)
        mstW = 0
        for w, u, v, i in newEdges:
            if uf.union(u, v):
                mstW += w

        critical = []
        pseudo = []
        # go through all edges
        #-- check if each edge is critical or pseudo critical 
        for edgeW, n1, n2, i in newEdges:
            # exclude 
            # -- critical if cannot make single component or weight > mstW
            #-- continue if critical
            uf = UnionFind(n)
            weight = 0
            for w, v1, v2, j in newEdges:
                if j == i:
                    continue
                if uf.union(v1, v2):
                    weight += w
            if uf.components != 1 or weight > mstW:
                critical.append(i)
                continue
            
            # try forcing inclusion, mstW == w
            uf = UnionFind(n)
            uf.union(n1, n2)
            weight = edgeW
            for w, v1, v2, j in newEdges:
                if uf.union(v1, v2):
                    weight += w
            if weight == mstW:
                pseudo.append(i)



        # return both
        return [critical, pseudo]













        
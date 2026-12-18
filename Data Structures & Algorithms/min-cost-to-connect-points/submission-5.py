class UnionFind:
    def __init__(self, n):
        self.parents = [i for i in range(n+1)]
        self.size = [1] * (n+1)
    
    def find(self, x):
        if self.parents[x] != x:
            self.parents[x] = self.find(self.parents[x])
        return self.parents[x]
    
    def union(self, u, v):
        rootU = self.find(u)
        rootV = self.find(v)

        if rootU == rootV:
            return False
        
        if self.size[rootU] < self.size[rootV]:
            rootU, rootV = rootV, rootU
        
        self.parents[rootV] = rootU
        self.size[rootU] += self.size[rootV]

        return True

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        uf = UnionFind(len(points))

        edges = []
        for i in range(len(points)):
            x1, y1 = points[i]
            for j in range(i+1, len(points)):
                x2, y2 = points[j]
                # diff 
                #create 2 edges
                diff = abs(x2 - x1) + abs(y2-y1)
                edges.append([diff, i, j])
        
        edges.sort()

        cost = 0
        # go through edges & union those that have not been union, & for every union
        #-- we are connecting unconnected components & adding to cost
        for dist, n1, n2 in edges:
            if uf.union(n1, n2):
                cost += dist
        return cost








        
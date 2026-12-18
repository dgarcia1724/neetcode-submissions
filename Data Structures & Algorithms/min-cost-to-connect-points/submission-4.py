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
            for j in range(i+1, len(points)):
                # diff 
                #create 2 edges
                diff = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
                edges.append([diff, i, j])
        
        edges.sort()

        cost = 0
        # go through edges & union those that have not been union, & for every union
        #-- we are connecting unconnected components & adding to cost
        for dist, n1, n2 in edges:
            if uf.union(n1, n2):
                cost += dist
        return cost








        
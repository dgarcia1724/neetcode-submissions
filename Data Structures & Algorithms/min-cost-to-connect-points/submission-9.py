class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # lets build adj list 

        N = len(points)

        adj = {i:[] for i in range(N)}
        for i in range(N):
            x1, y1 = points[i]
            for j in range(N):
                x2, y2 = points[j]
                dist = abs(x2-x1) + abs(y2-y1)
                adj[i].append([dist, j])
                adj[j].append([dist, i])
        
        minHeap = [[0, 0]] # cost, point

        visited = set()

        res = 0
        while len(visited) < N:
            cost, point = heapq.heappop(minHeap)

            #
            if point in visited:
                continue
            
            visited.add(point)
            res += cost

            for neiCost, nei in adj[point]:
                # check if nei in visited
                #--- if not, then add its cost to the heap
                if nei not in visited:
                    heapq.heappush(minHeap, [neiCost, nei])
        return res



        
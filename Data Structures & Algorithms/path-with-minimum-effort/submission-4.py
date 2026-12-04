class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        ROWS, COLS = len(heights), len(heights[0])


        minHeap = [[0,0,0]] # max absolute distance between 2 cells, r, c 


        visited = set()
        # while minHeap

        directions = [[0,1],[0,-1],[-1,0],[1,0]]

        while minHeap:
            # pop
            dist, r, c = heapq.heappop(minHeap)

            if (r,c) in visited:
                continue
            
            # 
            visited.add((r,c))
            if (r,c) == (ROWS- 1, COLS - 1):
                return dist
            
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                # check if in bounds & not visited 
                if (
                    nr < 0 or nr >= ROWS or
                    nc < 0 or nc >= COLS or
                    (nr, nc) in visited
                ):
                    continue
                # then add to heap, w distance & new cordinates
                #--- get max
                #---- distance & new cordinates
                maxDistance = max(dist, abs(heights[nr][nc] - heights[r][c]))
                heapq.heappush(minHeap, [maxDistance, nr, nc])
            
            










        
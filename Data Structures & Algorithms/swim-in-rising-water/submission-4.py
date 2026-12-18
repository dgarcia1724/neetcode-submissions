class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        minHeap = [ [grid[0][0], 0, 0] ]

        time = 0

        visited = set()

        directions = [
            (0,1),
            (1,0),
            (-1,0),
            (0,-1),
        ]

        while minHeap:
            # pop from minHeap
            t, r,c = heapq.heappop(minHeap) 

            # check if visited, then skip
            if (r,c) in visited:
                continue
            # add to visited
            visited.add((r,c))
            time = t
            #if we reach end, return time 
            if (r,c) == (rows-1, cols-1):
                return time

            # go through neighbors
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if (
                    nr < 0 or nr >= rows
                    or nc < 0 or nc >= cols
                    or (nr,nc) in visited
                ):
                    continue
                newTime = max(time, grid[nr][nc])
                heapq.heappush(minHeap, [newTime, nr, nc])


        
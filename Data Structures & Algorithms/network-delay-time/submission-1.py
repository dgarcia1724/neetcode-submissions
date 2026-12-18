class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = collections.defaultdict(list)

        for u, v, w in times:
            adj[u].append((v,w))
        

        minHeap = [(0, k)]
        


        time = 0
        visited = set()

        while minHeap:
            # pop from minHeap
            # -- w, node
            w, node = heapq.heappop(minHeap)

            # check if visited: continue
            if node in visited:
                continue
            
            visited.add(node)

            # time
            time = w

            # iterate through all neighbors
            for dst, weight in adj[node]:
                # check if visited & if not
                #--- add to minHeap & increase cumulative time
                if dst not in visited:
                    heapq.heappush(minHeap, (w + weight, dst))
        

        if len(visited) == n:
            return time
        # if we visit all, then return time
        return -1
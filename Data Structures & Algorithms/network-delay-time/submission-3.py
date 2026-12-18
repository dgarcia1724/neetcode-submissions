class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:

        adj = collections.defaultdict(list)

        for u,v,w in times:
            adj[u].append((v, w))
        
        # minheap
        minHeap = [(0, k)]

        time = 0

        visited = set()


        # 
        while minHeap:
            # pop
            w, node = heapq.heappop(minHeap)

            if node in visited:
                continue
            visited.add(node)
            time = w

            for nei, weight in adj[node]:
                if nei not in visited:
                    heapq.heappush(minHeap, (w+weight, nei))

        

        if len(visited) == n:
            return time
        return -1
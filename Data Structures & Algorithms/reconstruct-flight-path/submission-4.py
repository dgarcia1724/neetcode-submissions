class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:

        tickets.sort(reverse=True)

        # adj list
        adj = collections.defaultdict(list)
        for src, dst in tickets:
            adj[src].append(dst)
        
        res = []
        def dfs(node):
            # going through all of the edges
            while adj[node]:
                nei = adj[node].pop()
                dfs(nei)

            res.append(node)
        
        dfs("JFK")
        return res[::-1]
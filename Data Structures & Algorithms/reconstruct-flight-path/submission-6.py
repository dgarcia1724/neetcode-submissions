class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        tickets.sort(reverse=True)
        adj = collections.defaultdict(list)

        for n1, n2 in tickets:
            adj[n1].append(n2)
        
        res = []
        
        def dfs(node):
            while adj[node]:
                nei = adj[node].pop()
                dfs(nei)
            res.append(node)
        


        dfs("JFK")
        return res[::-1]
        
class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:

        tickets.sort(reverse=True)
        # e * loge
        adj = collections.defaultdict(list) # src -> [dst]
        for src, dst in tickets:
            adj[src].append(dst)

        res = []
        def dfs(src):
            while adj[src]:
                dst = adj[src].pop()
                dfs(dst)

            res.append(src)
        
        dfs("JFK")
        return res[::-1]






        
class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if n == 1:
            return [0]
        # create adj list

        # we know that root of mht, is at the center of diameter.
        # at most 2 centers

        # get the leaves & get rid of leaves layer by layer until left with at most 2.

        adj = collections.defaultdict(set)

        for n1, n2 in edges:
            adj[n1].add(n2)
            adj[n2].add(n1)
        
        # get leaves
        leaves = collections.deque()

        #go through each node 
        for node in range(n):
            # check length of neighs
            neighbors = len(adj[node])
        
            # if one, add node to leaves
            if neighbors == 1:
                leaves.append(node)
        
        while n > 2:
            n -= len(leaves)
            for i in range(len(leaves)):
                #go through all neigbhors of leave
                    # remove the leaf from the neighbors  list
                    # check if neighbors list is now == 1, then add neighbor to leaves
                leaf = leaves.popleft()
                for nei in adj[leaf]:
                    adj[nei].remove(leaf)
                    if len(adj[nei]) == 1:
                        leaves.append(nei)

        return list(leaves)
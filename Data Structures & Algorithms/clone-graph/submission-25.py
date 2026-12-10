"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None

        # hashmap
        # -key => val
        # - original => clone

        # 
        originalToClone = {}
        
        def dfs(node):
            if node in originalToClone:
                return originalToClone[node]
            
            clone = Node(node.val)
            originalToClone[node] = clone

            for nei in node.neighbors:
                clone.neighbors.append(dfs(nei))
            return clone
        
        return dfs(node)
        
"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        cloneMap = {} # original_node : copy node
        
        def dfs(curr):
            # base case

            if not curr:
                return None
            
            if curr in cloneMap:
                return cloneMap[curr]
            

            # creating copy
            copy = Node(curr.val)

            # storing copy in map
            cloneMap[curr] = copy
            # looping over neighbors
            for n in curr.neighbors:
                copy.neighbors.append(dfs(n))
            
            return copy

        return dfs(node)
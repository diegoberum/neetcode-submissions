"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        if not node:
            return None

        hashmap = {}
        def dfs(n):
            
            if not n:
                return None

            if n in hashmap:
                return hashmap[n]

            copy = Node(n.val)
            hashmap[n] = copy


            for nei in n.neighbors:
                copy.neighbors.append(dfs(nei))
            
            return copy
            
        return dfs(node)


        
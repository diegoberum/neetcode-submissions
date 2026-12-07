# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        if not root:
            return True
        
        def valid(node, lb, rb):
            
            if not node:
                return True

            if not (lb < node.val < rb):
                return False
            
            
            return (valid(node.right, node.val, rb) and valid(node.left, lb, node.val))


        return valid(root, float("-inf"), float("inf"))
        
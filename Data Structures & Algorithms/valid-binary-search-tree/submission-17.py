# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def dfs(node, range_min, range_max) -> bool:
            if not node:
                return True
            
            if not (range_min < node.val and node.val < range_max):
                return False
            
            left = dfs(node.left, range_min, node.val)
            right = dfs(node.right, node.val, range_max)

            return left and right

        return dfs(root, float('-inf'), float('inf'))
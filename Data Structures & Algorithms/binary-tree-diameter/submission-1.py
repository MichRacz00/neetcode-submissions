# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        self.max_d = 0

        def calcMaxDepth(root: Optional[TreeNode]) -> int:
            if not root:
                return 1
            l, r = 0, 0
            if root.left:
                l = calcMaxDepth(root.left)
            if root.right:
                r = calcMaxDepth(root.right)

            self.max_d = max(self.max_d, l + r)
            return max(l, r) + 1

        calcMaxDepth(root)

        return self.max_d
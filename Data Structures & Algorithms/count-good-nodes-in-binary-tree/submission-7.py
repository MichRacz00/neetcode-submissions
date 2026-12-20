# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.good_count = 0

        def dfs(node, cur_min) -> int:
            if not node:
                return cur_min

            if node.val >= cur_min:
                self.good_count += 1
                cur_min = max(node.val, cur_min)

            dfs(node.left, cur_min)
            dfs(node.right, cur_min)

        dfs(root, root.val)
        return self.good_count
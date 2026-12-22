# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        indices = {val: idx for idx, val in enumerate(inorder)}
        self.pre_idx = 0
        def dfs(left, right):
            if left > right:
                return None

            root_val = preorder[self.pre_idx]
            self.pre_idx += 1

            i = indices[root_val]

            left_tree = dfs(left, i - 1)
            right_tree = dfs(i + 1, right)

            return TreeNode(root_val, left_tree, right_tree)

        return dfs(0, len(preorder) - 1)
        
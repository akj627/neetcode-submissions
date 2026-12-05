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

        return self.isBounds(float('-inf'), float('inf'), root)

    def isBounds(self, mn, mx, node) -> bool:
        if not node:
            return True

        if node.val <= mn:
            return False

        if node.val >= mx:
            return False

        return self.isBounds(mn, node.val, node.left) and self.isBounds(node.val, mx, node.right)
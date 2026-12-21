# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        if not root:
            return 0

        def dfs(root) -> int:
            if root.left:
                ret = dfs(root.left)
                if ret is not None:
                    return ret         

            self.cnt += 1
            if self.cnt == k:
                return root.val

            if root.right:
                ret = dfs(root.right)
                if ret is not None:
                    return ret         

        self.cnt = 0
        return dfs(root)

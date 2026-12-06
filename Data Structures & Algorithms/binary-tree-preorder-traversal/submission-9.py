# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[
        TreeNode]) -> List[int]:

        res = []

        self.dfs(root, res)
        return res

    def dfs(self, root, res):
        if not root:
            return

        res.append(root.val)
        self.dfs(root.left, res)
        self.dfs(root.right, res)

        '''
        if not root:
            return res

        stk = [root]

        while stk:
            curr = stk.pop()
            res.append(curr.val)
            if curr.right:
                stk.append(curr.right)

            if curr.left:
                stk.append(curr.left)

        return res
'''

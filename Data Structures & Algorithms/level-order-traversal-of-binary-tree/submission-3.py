# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        res = []
        qu = deque([root])

        while qu:
            lenQ = len(qu)
            resinner = []
            for _ in range(lenQ):
                curr = qu.popleft()
                resinner.append(curr.val)

                if curr.left:
                    qu.append(curr.left)

                if curr.right:
                    qu.append(curr.right)
            res.append(resinner)
        return res
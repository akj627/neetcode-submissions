# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        qu = deque([root])

        res = []

        while qu:
            lenQ = len(qu)
            for i in range(lenQ):
                curr = qu.popleft()
                if i == lenQ - 1:
                    res.append(curr.val)

                if curr.left:
                    qu.append(curr.left)

                if curr.right:
                    qu.append(curr.right)

        return res
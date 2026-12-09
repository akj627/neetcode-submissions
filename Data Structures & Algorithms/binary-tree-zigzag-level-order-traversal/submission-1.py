# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []

        res = []

        qu = deque([root])
        rtol = False

        while qu:
            lenQ = len(qu)
            resinner = [0] * lenQ

            for i in range(lenQ):
                curr = qu.popleft()
                if rtol:
                    resinner[lenQ - 1 - i] = curr.val
                else:
                    resinner[i] = curr.val

                if curr.left:
                    qu.append(curr.left)
                if curr.right:
                    qu.append(curr.right)

            rtol = not rtol
            res.append(resinner)
        return res
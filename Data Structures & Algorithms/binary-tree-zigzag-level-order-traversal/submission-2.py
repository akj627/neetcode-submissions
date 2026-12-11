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

        qu = deque([root])
        res = []
        ltor = True

        while qu:
            lenQ = len(qu)

            resinn = [0] * lenQ
            for i in range(lenQ):
                curr = qu.popleft()
                if ltor:
                    resinn[i] = curr.val
                else:
                    resinn[lenQ - 1 - i] = curr.val

                if curr.left:
                    qu.append(curr.left)
                if curr.right:
                    qu.append(curr.right)
            ltor = not ltor
            res.append(resinn)
        return res
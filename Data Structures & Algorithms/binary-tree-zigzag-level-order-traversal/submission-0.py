# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []

        if not root:
            return res

        qu = deque([root])
        rtol = False

        while qu:
            lenq = len(qu)
            resinn = [0] * lenq

            for i in range(lenq):
                curr = qu.popleft()

                if rtol:
                    resinn[lenq - i - 1] = curr.val
                else:
                    resinn[i] = curr.val

                if curr.left:
                    qu.append(curr.left)
                if curr.right:
                    qu.append(curr.right)

            res.append(resinn)
            rtol = not rtol
        
        return res

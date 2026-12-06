# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []

        if not root:
            return res

        qu = deque([root])

        while qu:
            resinn = []
            lenq = len(qu)
            # 2,3
            for i in range(lenq):
                curr = qu.popleft()
                resinn.append(curr.val)

                if curr.left:
                    qu.append(curr.left)
                if curr.right:
                    qu.append(curr.right)

            res.append(resinn)

        return res
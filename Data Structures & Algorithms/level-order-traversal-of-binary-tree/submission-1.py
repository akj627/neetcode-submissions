# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        resArr = []
        if not root:
            return resArr

        qu = deque([root])

        while qu:
            qLen = len(qu)
            res = []
            for i in range(qLen):
                curr = qu.popleft()
                res.append(curr.val)
                if curr.left:
                    qu.append(curr.left)#2,3

                if curr.right:
                    qu.append(curr.right)
            resArr.append(res)
        return resArr
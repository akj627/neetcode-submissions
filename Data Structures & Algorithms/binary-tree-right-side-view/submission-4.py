# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:

        res = []

        if root is None:
            return res

        sq = deque([root])
        while sq:
            qlen = len(sq)
            for i in range(qlen):
                curr = sq.popleft()
                if qlen == i + 1:
                    res.append(curr.val)
                
                if curr.left:
                    sq.append(curr.left)
                    
                if curr.right:
                    sq.append(curr.right)

        return res

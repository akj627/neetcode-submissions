# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        '''
        if not p and not q:
            return True

        if (p and not q) or (not p and q):
            return False

        if p.val != q.val:
            return False

        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
        '''

        pq = deque([(p,q)])

        while pq:
            p, q = pq.popleft()

            if not p and not q:
                continue

            if (p and not q) or (not p and q):
                return False

            if p.val != q.val:
                return False

            pq.append((p.left, q.left))
            pq.append((p.right, q.right))

        return True

            

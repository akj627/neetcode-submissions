# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        pq = deque([(p, q)])

        while pq:
            one, two = pq.popleft()

            if not one and not two:
                continue        
                    
            if (not one and two) or (one and not two):
                return False

            if one.val != two.val:
                return False
            
            pq.append((one.left, two.left))
            pq.append((one.right, two.right))

        return True
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:

        if not root:
            return []

        st = [root]

        result = []
        while len(st) > 0:
            popp = st.pop()
            result.append(popp.val)

            if popp.right:
                st.append(popp.right)

            if popp.left:
                st.append(popp.left)

        return result
'''
        curr, stk = root, []
        res = []

        while curr or stk:
            if curr:
                res.append (curr.val)
                stk.append (curr.right)
                curr = curr.left
            else:
                curr = stk.pop()

        return res
'''
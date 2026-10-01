# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        stack=[root]
        sol=[]
        while stack:
            node=stack.pop()
            if node is None:break
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
            sol.append(node.val)
        return sol

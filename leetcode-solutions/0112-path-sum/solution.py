# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        if root is None:
            return False
        stack=[(root,root.val)]
        while stack:
            node,som=stack.pop()
            if node.left is None and node.right is None and som==targetSum:
                return True
            if node.left:
                stack.append((node.left,node.left.val+som))
            if node.right:
                stack.append((node.right,node.right.val+som))
        return False

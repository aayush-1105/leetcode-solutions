# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        if root is None:return 0
        sol=999999
        stack=[(root,1)]
        while stack:
            node,depth=stack.pop()
            if node and node.left or node and node.right or node and (node.left and node.right):
                stack.extend([(node.left,depth+1),(node.right,depth+1)])
            else:
                if node is not None:
                    sol=min(depth,sol)      
        return sol

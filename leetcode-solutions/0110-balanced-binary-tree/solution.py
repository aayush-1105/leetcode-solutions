# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        if root is None:
            return True
        def maxheight(root,height):
            if root is None:
                return 0
            stack=[(root,height)]
            max_depth=height
            while stack:
                node,depth=stack.pop()
                max_depth=max(max_depth,depth)
                if node.left and node.right:
                    stack.extend([(node.left,depth+1),(node.right,depth+1)])
                elif node.left:
                    stack.append((node.left,depth+1))
                elif node.right:
                    stack.append((node.right,depth+1))
            return max_depth
        stack=[(root,1)]
        stack.append((root,1))
        while stack:
            print("len of stack:",len(stack))

            node,height=stack.pop()
            print(node.val)
            if node.right:
                y=maxheight(node.right,1)
                print("appened right :",node.right.val)
                #print(node.val,node.right.val,height)
            else:
                y=0
            if node.left:
                x=maxheight(node.left,1)
                print("appened left: ",node.left.val)
                #print(node.val,node.left.val,height)
            else:
                x=0
            print("x,y is :",x,y)
            if x-y not in [0,-1,1]:
                return False
            if node.left:
                stack.append((node.left,height+1))
            if node.right:
                stack.append((node.right,height+1))
            '''if node.left and node.right:
                stack.extend([(node.left,height+1),(node.right,height+1)])'''
 
        return True


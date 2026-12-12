# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        
        def helper(root,ans):
            
            if root is None:
                return 


            if root.left is None and root.right is None:
                ans.append(root.val)
                return 

            helper(root.left,ans)
            helper(root.right,ans)

        
        tree1,tree2=[],[]

        helper(root1,tree1)
        helper(root2,tree2)


        return tree1==tree2
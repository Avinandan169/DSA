# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isSameTree(self, p, q):
        """
        :type p: Optional[TreeNode]
        :type q: Optional[TreeNode]
        :rtype: bool
        """
        #Avinandan169
        res1=[]
        res2=[]
        def dfs(node,res):
            if not node:
                res.append(None)
                return
            res.append(node.val)
            dfs(node.left,res)
            dfs(node.right,res)
        dfs(p,res1)
        dfs(q,res2)
        return res1==res2






        
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def distributeCoins(self, root: Optional[TreeNode]) -> int:
        res = 0

        def dfs(node):
            nonlocal res
            if not node:
                return [0,0]
            
            lsize,lcoins = dfs(node.left) 
            rsize,rcoins = dfs(node.right)

            size = lsize + rsize + 1
            coins = node.val + lcoins + rcoins

            res += abs(size-coins)

            return [size,coins] 

        dfs(root)
        return res
        
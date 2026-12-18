from typing import Optional

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # We use a list to store the max_sum so it can be modified 
        # inside the recursive helper function (acting like a global variable).
        self.max_sum = float('-inf')

        def get_max_gain(node):
            if not node:
                return 0

            # Recursively get the max gain from left and right subtrees.
            # If a subtree returns a negative value, we ignore it (take 0)
            # because adding a negative path would only decrease our sum.
            left_gain = max(get_max_gain(node.left), 0)
            right_gain = max(get_max_gain(node.right), 0)

            # The price of the "current" path where this node is the peak.
            # This path connects the left subtree, the node, and the right subtree.
            current_path_sum = node.val + left_gain + right_gain

            # Update the global maximum if the path peaking at this node is better.
            self.max_sum = max(self.max_sum, current_path_sum)

            # For the parent node, we can only return the path that 
            # continues through one of the branches (left or right).
            return node.val + max(left_gain, right_gain)

        get_max_gain(root)
        return self.max_sum
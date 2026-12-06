# Created by Eddie Ho at 2026/12/06 12:27
# leetgo: 1.5.2
# https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/

from typing import *

from leetgo_py import *

# @lc code=begin

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None


class Solution:
    def lowestCommonAncestor(
        self, root: "TreeNode", p: "TreeNode", q: "TreeNode"
    ) -> "TreeNode":
        def dfs(
            root: Optional["TreeNode"],
            target: "TreeNode",
            order: List["TreeNode"],
        ) -> bool:
            if root is None:
                return False

            order.append(root)
            if root == target:
                return True

            if dfs(root.left, target, order):
                return True
            if dfs(root.right, target, order):
                return True

            order.pop()
            return False

        pOrder = []
        dfs(root, p, pOrder)
        qOrder = []
        dfs(root, q, qOrder)

        mnLen = min(len(pOrder), len(qOrder))
        ans = pOrder[0]
        for idx in range(mnLen):
            if pOrder[idx] == qOrder[idx]:
                ans = pOrder[idx]
            else:
                break
        return ans


# @lc code=end

# Warning: this is a manual question, the generated test code may be incorrect.
if __name__ == "__main__":
    root: TreeNode = deserialize("TreeNode", read_line())
    p: int = deserialize("int", read_line())
    q: int = deserialize("int", read_line())
    ans = Solution().lowestCommonAncestor(root, p, q)
    print("\noutput:", serialize(ans, "TreeNode"))

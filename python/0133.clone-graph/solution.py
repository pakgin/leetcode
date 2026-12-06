# Created by Eddie Ho at 2026/12/06 00:08
# leetgo: 1.5.2
# https://leetcode.com/problems/clone-graph/

from typing import *

from leetgo_py import *

# @lc code=begin

"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional


class Solution:
    def cloneGraph(self, node: Optional["Node"]) -> Optional["Node"]:
        map = {}

        def deepCopy(root: Optional["Node"]) -> Optional["Node"]:
            if root is None:
                return None
            newNode = Node(root.val)
            map[root] = newNode
            newNeigs = []
            for neig in root.neighbors:
                if neig not in map:
                    map[neig] = deepCopy(neig)
                newNeigs.append(map[neig])
            newNode.neighbors = newNeigs
            return newNode

        return deepCopy(node)


# @lc code=end

# Warning: this is a manual question, the generated test code may be incorrect.
if __name__ == "__main__":
    edges: List[List[int]] = deserialize("List[List[int]]", read_line())
    ans = Solution().cloneGraph(edges)
    print("\noutput:", serialize(ans, "boolean"))

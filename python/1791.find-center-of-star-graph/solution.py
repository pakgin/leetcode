# Created by Eddie Ho at 2026/12/31 02:19
# leetgo: 1.5.2
# https://leetcode.com/problems/find-center-of-star-graph/

from collections import defaultdict
from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        n = len(edges)
        adj = defaultdict(int)
        for u, v in edges:
            adj[u] += 1
            adj[v] += 1
            if adj[u] == n:
                return u
            if adj[v] == n:
                return v
        return -1


# @lc code=end

if __name__ == "__main__":
    edges: List[List[int]] = deserialize("List[List[int]]", read_line())
    ans = Solution().findCenter(edges)
    print("\noutput:", serialize(ans, "integer"))

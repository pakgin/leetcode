# Created by Eddie Ho at 2026/12/28 18:14
# leetgo: 1.5.2
# https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/

from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        nodes = [(1 << v, pre[v], score[v]) for v in range(n)]
        f = [-1] * (1 << n)
        f[0] = 0
        for s, profit in enumerate(f):
            if profit == -1:
                continue
            pos = s.bit_count() + 1
            for bit, need, val in nodes:
                if s & bit or s & need != need:
                    continue
                t = s | bit
                candidate = profit + pos * val
                if candidate > f[t]:
                    f[t] = candidate
        return f[-1]


# @lc code=end

if __name__ == "__main__":
    n: int = deserialize("int", read_line())
    edges: List[List[int]] = deserialize("List[List[int]]", read_line())
    score: List[int] = deserialize("List[int]", read_line())
    ans = Solution().maxProfit(n, edges, score)
    print("\noutput:", serialize(ans, "integer"))

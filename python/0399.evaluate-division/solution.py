# Created by Eddie Ho at 2026/12/06 10:56
# leetgo: 1.5.2
# https://leetcode.com/problems/evaluate-division/

from collections import defaultdict, deque
from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def calcEquation(
        self, equations: List[List[str]], values: List[float], queries: List[List[str]]
    ) -> List[float]:
        known = set()
        adj = defaultdict(list)
        for eq, val in zip(equations, values):
            a, b = eq
            known.update(set((a, b)))
            adj[a].append((b, val))
            adj[b].append((a, 1 / val))

        def bfs(seen: set[str], start: str, target: str) -> float:
            if start == target and start in known and target in known:
                return 1.0

            q = deque()
            q.append((start, -1.0))

            while q:
                cur, curVal = q.popleft()
                seen.add(cur)
                if cur == target:
                    return curVal
                for cand, val in adj[cur]:
                    if cand not in seen:
                        newVal = val if curVal == -1.0 else curVal * val
                        q.append((cand, newVal))

            return -1.0

        ans = [-1.0] * len(queries)
        for i, q in enumerate(queries):
            a, b = q
            seen = set()
            ans[i] = bfs(seen, a, b)
        return ans


# @lc code=end

if __name__ == "__main__":
    equations: List[List[str]] = deserialize("List[List[str]]", read_line())
    values: List[float] = deserialize("List[float]", read_line())
    queries: List[List[str]] = deserialize("List[List[str]]", read_line())
    ans = Solution().calcEquation(equations, values, queries)
    print("\noutput:", serialize(ans, "double[]"))

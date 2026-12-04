# Created by Eddie Ho at 2026/12/03 13:08
# leetgo: 1.5.2
# https://leetcode.com/problems/smallest-string-with-swaps/

from collections import defaultdict
from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        visited = [False] * n
        graph = defaultdict(list)
        for a, b in pairs:
            graph[a].append(b)
            graph[b].append(a)

        def dfs(s: str, i: int, chars: List[str], idxs: List[int]):
            chars.append(s[i])
            idxs.append(i)

            visited[i] = True

            for adj in graph[i]:
                if not visited[adj]:
                    dfs(s, adj, chars, idxs)

        ans = [""] * n
        for i in range(n):
            if not visited[i]:
                chars = []
                idxs = []

                dfs(s, i, chars, idxs)
                chars.sort()
                idxs.sort()

                for j in range(len(chars)):
                    ans[idxs[j]] = chars[j]

        return "".join(ans)


# @lc code=end

if __name__ == "__main__":
    s: str = deserialize("str", read_line())
    pairs: List[List[int]] = deserialize("List[List[int]]", read_line())
    ans = Solution().smallestStringWithSwaps(s, pairs)
    print("\noutput:", serialize(ans, "string"))

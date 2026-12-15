# Created by Eddie Ho at 2026/12/14 18:52
# leetgo: 1.5.2
# https://leetcode.com/problems/find-all-groups-of-farmland/

from collections import deque
from typing import *

from leetgo_py import *


# @lc code=begin
class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        n, m = len(land), len(land[0])
        seen = set()
        ans = []
        for r in range(n):
            for c in range(m):
                if land[r][c] == 1 and (r, c) not in seen:
                    seen.add((r, c))  # mark on push
                    q = deque([(r, c)])
                    br, bc = r, c
                    while q:
                        x, y = q.popleft()
                        br, bc = max(br, x), max(bc, y)
                        for dx, dy in dirs:
                            nx, ny = x + dx, y + dy
                            if (
                                0 <= nx < n
                                and 0 <= ny < m
                                and land[nx][ny] == 1
                                and (nx, ny) not in seen
                            ):
                                seen.add((nx, ny))  # mark on push
                                q.append((nx, ny))
                    ans.append([r, c, br, bc])
        return ans


# @lc code=end

if __name__ == "__main__":
    land: List[List[int]] = deserialize("List[List[int]]", read_line())
    ans = Solution().findFarmland(land)
    print("\noutput:", serialize(ans, "integer[][]"))

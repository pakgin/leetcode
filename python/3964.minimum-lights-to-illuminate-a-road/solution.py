# Created by Eddie Ho at 2026/12/27 22:09
# leetgo: 1.5.2
# https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/

from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v:
                diff[max(0, i - v)] += 1
                diff[min(n - 1, i + v) + 1] -= 1

        ans = cur = 0
        skip = -1
        for i in range(n):
            cur += diff[i]
            if cur == 0 and i > skip:
                ans += 1
                skip = i + 2

        return ans


# @lc code=end

if __name__ == "__main__":
    lights: List[int] = deserialize("List[int]", read_line())
    ans = Solution().minLights(lights)
    print("\noutput:", serialize(ans, "integer"))

# Created by Eddie Ho at 2026/12/24 16:26
# leetgo: 1.5.2
# https://leetcode.com/problems/bulb-switcher-ii/

from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        n = min(n, 3)
        if presses == 0:
            return 1
        if presses == 1:
            return [2, 3, 4][n - 1]
        if presses == 2:
            return [2, 4, 7][n - 1]
        return [2, 4, 8][n - 1]


# @lc code=end

if __name__ == "__main__":
    n: int = deserialize("int", read_line())
    presses: int = deserialize("int", read_line())
    ans = Solution().flipLights(n, presses)
    print("\noutput:", serialize(ans, "integer"))

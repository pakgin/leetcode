# Created by Eddie Ho at 2026/12/24 16:30
# leetgo: 1.5.2
# https://leetcode.com/problems/bulb-switcher/

from math import sqrt
from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def bulbSwitch(self, n: int) -> int:
        return int(sqrt(n))


# @lc code=end

if __name__ == "__main__":
    n: int = deserialize("int", read_line())
    ans = Solution().bulbSwitch(n)
    print("\noutput:", serialize(ans, "integer"))

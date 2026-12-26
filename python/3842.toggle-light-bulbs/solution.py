# Created by Eddie Ho at 2026/12/25 16:48
# leetgo: 1.5.2
# https://leetcode.com/problems/toggle-light-bulbs/

from collections import Counter
from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        return sorted(list(k for k, v in Counter(bulbs).items() if v % 2 != 0))


# @lc code=end

if __name__ == "__main__":
    bulbs: List[int] = deserialize("List[int]", read_line())
    ans = Solution().toggleLightBulbs(bulbs)
    print("\noutput:", serialize(ans, "integer[]"))

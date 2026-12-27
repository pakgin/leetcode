# Created by Eddie Ho at 2026/12/26 23:47
# leetgo: 1.5.2
# https://leetcode.com/problems/traffic-signal-color/

from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"

        if timer == 30:
            return "Orange"

        if 30 < timer <= 90:
            return "Red"

        return "Invalid"


# @lc code=end

if __name__ == "__main__":
    timer: int = deserialize("int", read_line())
    ans = Solution().trafficSignal(timer)
    print("\noutput:", serialize(ans, "string"))

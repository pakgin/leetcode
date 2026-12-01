# Created by Eddie Ho at 2026/11/30 21:46
# leetgo: 1.5.2
# https://leetcode.com/problems/ugly-number-iii/

import math
from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        lab = math.lcm(a, b)
        lac = math.lcm(a, c)
        lbc = math.lcm(b, c)
        labc = math.lcm(a, b, c)

        def countUgly(x: int) -> int:
            return x // a + x // b + x // c - x // lab - x // lac - x // lbc + x // labc

        lo, hi = 1, 2 * 10**9
        while lo < hi:
            mid = (lo + hi) // 2
            if countUgly(mid) >= n:
                hi = mid
            else:
                lo = mid + 1
        return lo


# @lc code=end

if __name__ == "__main__":
    n: int = deserialize("int", read_line())
    a: int = deserialize("int", read_line())
    b: int = deserialize("int", read_line())
    c: int = deserialize("int", read_line())
    ans = Solution().nthUglyNumber(n, a, b, c)
    print("\noutput:", serialize(ans, "integer"))

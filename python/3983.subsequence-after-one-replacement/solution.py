# Created by Eddie Ho at 2026/12/11 11:34
# leetgo: 1.5.2
# https://leetcode.com/problems/subsequence-after-one-replacement/

from collections import defaultdict
from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        a, b = -1, -1
        for ch in s:
            nb = t.find(ch, b + 1)
            b = min(a + 1, m if nb == -1 else nb)

            na = t.find(ch, a + 1)
            a = m if na == -1 else na

            if b >= m:
                return False

        return True


# @lc code=end

if __name__ == "__main__":
    s: str = deserialize("str", read_line())
    t: str = deserialize("str", read_line())
    ans = Solution().canMakeSubsequence(s, t)
    print("\noutput:", serialize(ans, "boolean"))

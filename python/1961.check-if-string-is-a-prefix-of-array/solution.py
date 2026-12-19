# Created by Eddie Ho at 2026/12/19 11:53
# leetgo: 1.5.2
# https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/

import itertools
from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n, l, k = len(s), 0, 0
        for i, w in enumerate(words, 1):
            nl = l + len(w)
            if nl < n:
                l += len(w)
                continue
            elif nl > n:
                return False
            else:
                k = i
                break

        return s == "".join(words[:k])


# @lc code=end

if __name__ == "__main__":
    s: str = deserialize("str", read_line())
    words: List[str] = deserialize("List[str]", read_line())
    ans = Solution().isPrefixString(s, words)
    print("\noutput:", serialize(ans, "boolean"))

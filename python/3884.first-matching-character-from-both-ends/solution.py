# Created by Eddie Ho at 2026/12/03 16:51
# leetgo: 1.5.2
# https://leetcode.com/problems/first-matching-character-from-both-ends/

from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n = len(s)
        for i in range(n):
            if s[i] == s[n - i - 1]:
                return i
        return -1


# @lc code=end

if __name__ == "__main__":
    s: str = deserialize("str", read_line())
    ans = Solution().firstMatchingIndex(s)
    print("\noutput:", serialize(ans, "integer"))

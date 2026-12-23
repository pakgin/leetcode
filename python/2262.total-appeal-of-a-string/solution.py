# Created by Eddie Ho at 2026/12/22 17:27
# leetgo: 1.5.2
# https://leetcode.com/problems/total-appeal-of-a-string/

from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last = [-1] * 26
        ans = 0
        for i, ch in enumerate(s):
            c = ord(ch) - ord("a")
            ans += (i - last[c]) * (n - i)
            last[c] = i
        return ans


# @lc code=end

if __name__ == "__main__":
    s: str = deserialize("str", read_line())
    ans = Solution().appealSum(s)
    print("\noutput:", serialize(ans, "long"))

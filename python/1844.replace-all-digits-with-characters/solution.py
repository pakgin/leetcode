# Created by Eddie Ho at 2026/12/13 11:38
# leetgo: 1.5.2
# https://leetcode.com/problems/replace-all-digits-with-characters/

from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def replaceDigits(self, s: str) -> str:
        n = len(s)
        ans = ""
        for i in range(n):
            if s[i].isdigit():
                ans += chr(ord(s[i - 1]) + int(s[i]))
            else:
                ans += s[i]
        return ans


# @lc code=end

if __name__ == "__main__":
    s: str = deserialize("str", read_line())
    ans = Solution().replaceDigits(s)
    print("\noutput:", serialize(ans, "string"))

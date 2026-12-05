# Created by Eddie Ho at 2026/12/04 21:58
# leetgo: 1.5.2
# https://leetcode.com/problems/resulting-string-after-adjacent-removals/


from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def resultingString(self, s: str) -> str:
        st = []
        for ch in s:
            if st and abs(ord(st[-1]) - ord(ch)) in (1, 25):
                st.pop()
            else:
                st.append(ch)
        return "".join(st)


# @lc code=end

if __name__ == "__main__":
    s: str = deserialize("str", read_line())
    ans = Solution().resultingString(s)
    print("\noutput:", serialize(ans, "string"))

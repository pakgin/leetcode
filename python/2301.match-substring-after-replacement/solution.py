# Created by Eddie Ho at 2026/12/09 09:54
# leetgo: 1.5.2
# https://leetcode.com/problems/match-substring-after-replacement/

from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        allowed = {(old, new) for old, new in mappings}
        k = len(sub)
        for i in range(len(s) - k + 1):
            if all(
                s[i + j] == sub[j] or (sub[j], s[i + j]) in allowed for j in range(k)
            ):
                return True
        return False


# @lc code=end

if __name__ == "__main__":
    s: str = deserialize("str", read_line())
    sub: str = deserialize("str", read_line())
    mappings: List[List[str]] = deserialize("List[List[str]]", read_line())
    ans = Solution().matchReplacement(s, sub, mappings)
    print("\noutput:", serialize(ans, "boolean"))

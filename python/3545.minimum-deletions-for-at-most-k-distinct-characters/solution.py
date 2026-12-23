# Created by Eddie Ho at 2026/12/21 23:45
# leetgo: 1.5.2
# https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/

from collections import Counter
from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        cnt = Counter(s)
        if len(cnt.keys()) <= k:
            return 0

        cnt = sorted(cnt.items(), key=lambda x: x[1])
        return sum(cnt[i][1] for i in range(len(cnt) - k))


# @lc code=end

if __name__ == "__main__":
    s: str = deserialize("str", read_line())
    k: int = deserialize("int", read_line())
    ans = Solution().minDeletion(s, k)
    print("\noutput:", serialize(ans, "integer"))

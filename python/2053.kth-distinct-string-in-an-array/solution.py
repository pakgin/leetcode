# Created by Eddie Ho at 2026/12/30 11:46
# leetgo: 1.5.2
# https://leetcode.com/problems/kth-distinct-string-in-an-array/

from collections import Counter
from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        cnt = Counter(arr)
        i = 0
        for s in arr:
            if cnt[s] == 1:
                i += 1
            if i == k:
                return s
        return ""


# @lc code=end

if __name__ == "__main__":
    arr: List[str] = deserialize("List[str]", read_line())
    k: int = deserialize("int", read_line())
    ans = Solution().kthDistinct(arr, k)
    print("\noutput:", serialize(ans, "string"))

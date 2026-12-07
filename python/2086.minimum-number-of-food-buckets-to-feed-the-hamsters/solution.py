# Created by Eddie Ho at 2026/12/06 19:58
# leetgo: 1.5.2
# https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/

from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        dp = [0] * n
        for i in range(n):
            if hamsters[i] == ".":
                continue

            if (i - 1 < 0 or (0 < i and hamsters[i - 1] == "H")) and (
                i + 1 >= n or (i < n - 1 and hamsters[i + 1] == "H")
            ):
                return -1

            if (0 < i and dp[i - 1] == 1) or (i < n - 1 and dp[i + 1] == 1):
                continue

            if i < n - 1:
                dp[i + 1] = 1
            else:
                dp[i - 1] = 1

        return sum(dp)


# @lc code=end

if __name__ == "__main__":
    hamsters: str = deserialize("str", read_line())
    ans = Solution().minimumBuckets(hamsters)
    print("\noutput:", serialize(ans, "integer"))

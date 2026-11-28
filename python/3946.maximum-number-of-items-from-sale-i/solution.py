# Created by Eddie Ho at 2026/11/27 12:27
# leetgo: 1.5.2
# https://leetcode.com/problems/maximum-number-of-items-from-sale-i/

from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        dp = [0] * (budget + 1)
        minPrice = items[0][1]
        for f, p in items:
            cnt = 0
            minPrice = min(minPrice, p)
            for fi, pi in items:
                if fi % f == 0:
                    cnt += 1
            for j in range(budget, p - 1, -1):
                dp[j] = max(dp[j], dp[j - p] + cnt)
        ans = 0
        for i, v in enumerate(dp):
            ans = max(ans, v + (budget - i) // minPrice)
        return ans


# @lc code=end

if __name__ == "__main__":
    items: List[List[int]] = deserialize("List[List[int]]", read_line())
    budget: int = deserialize("int", read_line())
    ans = Solution().maximumSaleItems(items, budget)
    print("\noutput:", serialize(ans, "integer"))

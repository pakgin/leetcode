# Created by Eddie Ho at 2026/12/18 00:53
# leetgo: 1.5.2
# https://leetcode.com/problems/minimum-cost-to-divide-array-into-subarrays/

from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        s = [0] * (n + 1)
        c = [0] * (n + 1)
        for i in range(n):
            s[i + 1] = s[i] + nums[i]
            c[i + 1] = c[i] + cost[i]

        f = [0] * (n + 1)
        for i in range(1, n + 1):
            f[i] = min(
                f[j] + s[i] * (c[i] - c[j]) + k * (c[n] - c[j]) for j in range(i)
            )
        return f[n]


# @lc code=end

if __name__ == "__main__":
    nums: List[int] = deserialize("List[int]", read_line())
    cost: List[int] = deserialize("List[int]", read_line())
    k: int = deserialize("int", read_line())
    ans = Solution().minimumCost(nums, cost, k)
    print("\noutput:", serialize(ans, "long"))

# Created by Eddie Ho at 2026/11/23 17:34
# leetgo: 1.5.2
# https://leetcode.com/problems/maximum-subarray-with-equal-products/

import math
from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def maxLength(self, nums: List[int]) -> int:
        n = len(nums)
        ans = 0
        for i in range(n):
            for j in range(n + 1):
                if math.prod(nums[i:j]) == math.gcd(*nums[i:j]) * math.lcm(*nums[i:j]):
                    ans = max(ans, j - i)
        return ans


# @lc code=end

if __name__ == "__main__":
    nums: List[int] = deserialize("List[int]", read_line())
    ans = Solution().maxLength(nums)
    print("\noutput:", serialize(ans, "integer"))

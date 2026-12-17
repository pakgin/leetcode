# Created by Eddie Ho at 2026/12/17 13:37
# leetgo: 1.5.2
# https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/

from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        left = [1] * n  # left[i]: longest arithmetic run ending at i
        left[1] = 2
        for i in range(2, n):
            left[i] = (
                left[i - 1] + 1
                if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]
                else 2
            )
        right = [1] * n  # right[i]: longest arithmetic run starting at i
        right[n - 2] = 2
        for i in range(n - 3, -1, -1):
            right[i] = (
                right[i + 1] + 1
                if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]
                else 2
            )

        ans = min(n, max(left) + 1)  # change the element right next to a run
        for i in range(1, n - 1):  # change nums[i] to bridge the two sides
            gap = nums[i + 1] - nums[i - 1]
            if gap % 2:
                continue
            d = gap // 2
            l = left[i - 1] if i >= 2 and nums[i - 1] - nums[i - 2] == d else 1
            r = right[i + 1] if i + 2 < n and nums[i + 2] - nums[i + 1] == d else 1
            ans = max(ans, l + 1 + r)
        return ans


# @lc code=end

if __name__ == "__main__":
    nums: List[int] = deserialize("List[int]", read_line())
    ans = Solution().longestArithmetic(nums)
    print("\noutput:", serialize(ans, "integer"))

# Created by Eddie Ho at 2026/12/08 10:40
# leetgo: 1.5.2
# https://leetcode.com/problems/minimum-average-difference/

from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        prefixSum = [0] * n
        suffixSum = [0] * (n + 1)
        prefix = 0
        suffix = 0
        for i in range(n):
            prefix += nums[i]
            prefixSum[i] = prefix // (i + 1)
            suffix += nums[n - i - 1]
            suffixSum[n - i - 1] = suffix // (i + 1)

        ans = 0
        mn = 10**5 + 1
        for i in range(n):
            cur = abs(prefixSum[i] - suffixSum[i + 1])
            if cur < mn:
                mn = cur
                ans = i
        return ans


# @lc code=end

if __name__ == "__main__":
    nums: List[int] = deserialize("List[int]", read_line())
    ans = Solution().minimumAverageDifference(nums)
    print("\noutput:", serialize(ans, "integer"))

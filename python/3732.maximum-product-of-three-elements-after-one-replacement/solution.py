# Created by Eddie Ho at 2026/12/12 11:09
# leetgo: 1.5.2
# https://leetcode.com/problems/maximum-product-of-three-elements-after-one-replacement/

from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort(key=abs, reverse=True)
        return abs(nums[0]) * abs(nums[1]) * 100000


# @lc code=end

if __name__ == "__main__":
    nums: List[int] = deserialize("List[int]", read_line())
    ans = Solution().maxProduct(nums)
    print("\noutput:", serialize(ans, "long"))

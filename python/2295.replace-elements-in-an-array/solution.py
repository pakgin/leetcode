# Created by Eddie Ho at 2026/12/10 09:29
# leetgo: 1.5.2
# https://leetcode.com/problems/replace-elements-in-an-array/

from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        hm = {num: i for i, num in enumerate(nums)}
        for old, new in operations:
            if old in hm:
                i = hm[old]
                del hm[old]
                hm[new] = i
        ans = [0] * len(hm.keys())
        for num, i in hm.items():
            ans[i] = num
        return ans


# @lc code=end

if __name__ == "__main__":
    nums: List[int] = deserialize("List[int]", read_line())
    operations: List[List[int]] = deserialize("List[List[int]]", read_line())
    ans = Solution().arrayChange(nums, operations)
    print("\noutput:", serialize(ans, "integer[]"))

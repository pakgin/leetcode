# Created by Eddie Ho at 2026/11/24 22:51
# leetgo: 1.5.2
# https://leetcode.com/problems/smallest-unique-subarray/

from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def smallestUniqueSubarray(self, nums: List[int]) -> int:
        MOD = 10**7 + 7
        BASE = 10**5 + 7

        n = len(nums)
        h = [0] * (n + 1)
        p = [0] * (n + 1)
        p[0] = 1

        for i in range(n):
            h[i + 1] = (h[i] * BASE + nums[i]) % MOD
            p[i + 1] = p[i] * BASE % MOD

        def check(k: int):
            cnt = {}
            for l in range(n - k + 1):
                r = l + k
                key = (h[r] - h[l] * p[k] % MOD + MOD) % MOD
                cnt[key] = cnt.get(key, 0) + 1

            for times in cnt.values():
                if times == 1:
                    return True
            return False

        lo, hi = 0, n
        while lo < hi:
            mid = (lo + hi) // 2
            if check(mid):
                hi = mid
            else:
                lo = mid + 1
        return lo


# @lc code=end

if __name__ == "__main__":
    nums: List[int] = deserialize("List[int]", read_line())
    ans = Solution().smallestUniqueSubarray(nums)
    print("\noutput:", serialize(ans, "integer"))

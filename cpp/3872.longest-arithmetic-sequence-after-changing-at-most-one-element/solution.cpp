// Created by Eddie Ho at 2026/12/21 00:23
// leetgo: 1.5.2
// https://leetcode.com/problems/longest-arithmetic-sequence-after-changing-at-most-one-element/

#include "LC_IO.h"
#include <algorithm>
#include <bits/stdc++.h>
using namespace std;

// @lc code=begin

class Solution {
public:
  int longestArithmetic(vector<int> &nums) {
    int n = nums.size();
    vector<int> left(n, 1);
    left[1] = 2;
    for (int i = 2; i < n; i++) {
      left[i] = nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]
                    ? left[i - 1] + 1
                    : 2;
    }

    vector<int> right(n, 1);
    right[n - 2] = 2;
    for (int i = n - 3; i > -1; i--) {
      right[i] = nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]
                     ? right[i + 1] + 1
                     : 2;
    }

    int ans = min(n, *max_element(left.begin(), left.end()) + 1);
    for (int i = 1; i < n - 1; i++) {
      int gap = nums[i + 1] - nums[i - 1];
      if (gap % 2 != 0)
        continue;
      int d = gap / 2;
      int l = i >= 2 and nums[i - 1] - nums[i - 2] == d ? left[i - 1] : 1;
      int r = i + 2 < n and nums[i + 2] - nums[i + 1] == d ? right[i + 1] : 1;
      ans = max(ans, l + 1 + r);
    }
    return ans;
  }
};

// @lc code=end

int main() {
  ios_base::sync_with_stdio(false);
  try {
    vector<int> nums = LeetCodeIO::deserialize<vector<int>>(cin);

    Solution obj;
    auto res = obj.longestArithmetic(nums);

    stringstream out_stream;
    LeetCodeIO::print(out_stream, res);
    cout << "\noutput: " << out_stream.rdbuf() << '\n';
  } catch (const LeetCodeIO::Error &error) {
    cerr << "LC_IO: " << error.what() << '\n';
    return 2;
  }
  return 0;
}

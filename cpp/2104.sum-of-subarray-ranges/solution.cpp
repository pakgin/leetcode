// Created by Eddie Ho at 2026/12/20 23:51
// leetgo: 1.5.2
// https://leetcode.com/problems/sum-of-subarray-ranges/

#include "LC_IO.h"
#include <algorithm>
#include <bits/stdc++.h>
#include <climits>
using namespace std;

// @lc code=begin

class Solution {
public:
  long long subArrayRanges(vector<int> &nums) {
    long long ans = 0;
    for (int i = 0; i < nums.size(); i++) {
      int max_val = INT_MIN;
      int min_val = INT_MAX;
      for (int j = i; j < nums.size(); j++) {
        max_val = max(max_val, nums[j]);
        min_val = min(min_val, nums[j]);
        ans += max_val - min_val;
      }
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
    auto res = obj.subArrayRanges(nums);

    stringstream out_stream;
    LeetCodeIO::print(out_stream, res);
    cout << "\noutput: " << out_stream.rdbuf() << '\n';
  } catch (const LeetCodeIO::Error &error) {
    cerr << "LC_IO: " << error.what() << '\n';
    return 2;
  }
  return 0;
}

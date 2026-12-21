// Created by Eddie Ho at 2026/12/21 00:46
// leetgo: 1.5.2
// https://leetcode.com/problems/replace-elements-in-an-array/

#include "LC_IO.h"
#include <bits/stdc++.h>
#include <unordered_map>
#include <vector>
using namespace std;

// @lc code=begin

class Solution {
public:
  vector<int> arrayChange(vector<int> &nums, vector<vector<int>> &operations) {
    unordered_map<int, int> hm;
    for (int i = 0; i < nums.size(); i++) {
      hm[nums[i]] = i;
    }

    for (auto op : operations) {
      int old = op[0];
      int new_ = op[1];
      if (hm.find(old) != hm.end()) {
        int idx = hm[old];
        hm.erase(old);
        hm[new_] = idx;
      }
    }

    vector<int> ans(nums.size());
    for (const auto &[num, idx] : hm) {
      ans[idx] = num;
    }
    return ans;
  }
};

// @lc code=end

int main() {
  ios_base::sync_with_stdio(false);
  try {
    vector<int> nums = LeetCodeIO::deserialize<vector<int>>(cin);
    vector<vector<int>> operations =
        LeetCodeIO::deserialize<vector<vector<int>>>(cin);

    Solution obj;
    auto res = obj.arrayChange(nums, operations);

    stringstream out_stream;
    LeetCodeIO::print(out_stream, res);
    cout << "\noutput: " << out_stream.rdbuf() << '\n';
  } catch (const LeetCodeIO::Error &error) {
    cerr << "LC_IO: " << error.what() << '\n';
    return 2;
  }
  return 0;
}

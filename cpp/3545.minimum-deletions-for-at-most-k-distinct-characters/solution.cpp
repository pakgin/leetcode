// Created by Eddie Ho at 2026/12/21 23:54
// leetgo: 1.5.2
// https://leetcode.com/problems/minimum-deletions-for-at-most-k-distinct-characters/

#include "LC_IO.h"
#include <algorithm>
#include <bits/stdc++.h>
#include <numeric>
#include <unordered_map>
#include <utility>
#include <vector>
using namespace std;

// @lc code=begin

class Solution {
public:
  int minDeletion(string s, int k) {
    unordered_map<char, int> freq;
    for (char c : s)
      freq[c]++;

    if (freq.size() <= k)
      return 0;

    vector<pair<char, int>> rank(freq.begin(), freq.end());
    sort(rank.begin(), rank.end(),
         [](const auto &a, const auto &b) { return a.second > b.second; });
    return accumulate(rank.begin() + k, rank.end(), 0,
                      [](int current_sum, const auto &pair) {
                        return current_sum + pair.second;
                      });
  }
};

// @lc code=end

int main() {
  ios_base::sync_with_stdio(false);
  try {
    string s = LeetCodeIO::deserialize<string>(cin);
    int k = LeetCodeIO::deserialize<int>(cin);

    Solution obj;
    auto res = obj.minDeletion(s, k);

    stringstream out_stream;
    LeetCodeIO::print(out_stream, res);
    cout << "\noutput: " << out_stream.rdbuf() << '\n';
  } catch (const LeetCodeIO::Error &error) {
    cerr << "LC_IO: " << error.what() << '\n';
    return 2;
  }
  return 0;
}

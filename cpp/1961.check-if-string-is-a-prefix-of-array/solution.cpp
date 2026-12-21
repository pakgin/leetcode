// Created by Eddie Ho at 2026/12/21 00:04
// leetgo: 1.5.2
// https://leetcode.com/problems/check-if-string-is-a-prefix-of-array/

#include "LC_IO.h"
#include <bits/stdc++.h>
#include <numeric>
#include <vector>
using namespace std;

// @lc code=begin

class Solution {
public:
  bool isPrefixString(string s, vector<string> &words) {
    int n = s.size();
    int i = 0;
    int k = 0;
    for (int j = 0; j < words.size(); j++) {
      int d = words[j].size();
      if (i + d < n) {
        i += d;
      } else if (i + d > n) {
        return false;
      } else {
        k = j + 1;
        break;
      }
    }

    string prefix = accumulate(words.begin(), words.begin() + k, string{});
    return s == prefix;
  }
};

// @lc code=end

int main() {
  ios_base::sync_with_stdio(false);
  try {
    string s = LeetCodeIO::deserialize<string>(cin);
    vector<string> words = LeetCodeIO::deserialize<vector<string>>(cin);

    Solution obj;
    auto res = obj.isPrefixString(s, words);

    stringstream out_stream;
    LeetCodeIO::print(out_stream, res);
    cout << "\noutput: " << out_stream.rdbuf() << '\n';
  } catch (const LeetCodeIO::Error &error) {
    cerr << "LC_IO: " << error.what() << '\n';
    return 2;
  }
  return 0;
}

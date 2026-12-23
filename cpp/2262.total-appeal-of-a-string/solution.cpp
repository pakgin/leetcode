// Created by Eddie Ho at 2026/12/22 17:51
// leetgo: 1.5.2
// https://leetcode.com/problems/total-appeal-of-a-string/

#include "LC_IO.h"
#include <bits/stdc++.h>
using namespace std;

// @lc code=begin

class Solution {
public:
  long long appealSum(string s) {
    vector<int> last(26, -1);
    long long ans = 0;
    for (int i = 0; i < s.size(); i++) {
      int c = s[i] - 'a';
      ans += 1LL * (i - last[c]) * (s.size() - i);
      last[c] = i;
    }
    return ans;
  }
};

// @lc code=end

int main() {
  ios_base::sync_with_stdio(false);
  try {
    string s = LeetCodeIO::deserialize<string>(cin);

    Solution obj;
    auto res = obj.appealSum(s);

    stringstream out_stream;
    LeetCodeIO::print(out_stream, res);
    cout << "\noutput: " << out_stream.rdbuf() << '\n';
  } catch (const LeetCodeIO::Error &error) {
    cerr << "LC_IO: " << error.what() << '\n';
    return 2;
  }
  return 0;
}

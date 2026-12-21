// Created by Eddie Ho at 2026/12/21 10:46
// leetgo: 1.5.2
// https://leetcode.com/problems/replace-all-digits-with-characters/

#include "LC_IO.h"
#include <bits/stdc++.h>
#include <cctype>
using namespace std;

// @lc code=begin

class Solution {
public:
  string replaceDigits(string s) {
    string ans;
    ans.reserve(100);

    for (int i = 0; i < s.size(); i++) {
      auto ch = s[i];
      if (isdigit(ch)) {
        int digit = ch - '0';
        ans += s[i - 1] + digit;
      } else {
        ans += ch;
      }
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
    auto res = obj.replaceDigits(s);

    stringstream out_stream;
    LeetCodeIO::print(out_stream, res);
    cout << "\noutput: " << out_stream.rdbuf() << '\n';
  } catch (const LeetCodeIO::Error &error) {
    cerr << "LC_IO: " << error.what() << '\n';
    return 2;
  }
  return 0;
}

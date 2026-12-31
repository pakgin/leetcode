// Created by Eddie Ho at 2026/12/31 12:57
// leetgo: 1.5.2
// https://leetcode.com/problems/find-center-of-star-graph/

#include "LC_IO.h"
#include <bits/stdc++.h>
#include <unordered_map>
using namespace std;

// @lc code=begin

class Solution {
  public:
    int findCenter(vector<vector<int>> &edges) {
        int n = edges.size();
        unordered_map<int, int> adj;
        for (auto edge : edges) {
            adj[edge[0]]++;
            adj[edge[1]]++;
            if (adj[edge[0]] == n) {
                return edge[0];
            }
            if (adj[edge[1]] == n) {
                return edge[1];
            }
        }
        return -1;
    }
};

// @lc code=end

int main() {
    ios_base::sync_with_stdio(false);
    try {
        vector<vector<int>> edges =
            LeetCodeIO::deserialize<vector<vector<int>>>(cin);

        Solution obj;
        auto res = obj.findCenter(edges);

        stringstream out_stream;
        LeetCodeIO::print(out_stream, res);
        cout << "\noutput: " << out_stream.rdbuf() << '\n';
    } catch (const LeetCodeIO::Error &error) {
        cerr << "LC_IO: " << error.what() << '\n';
        return 2;
    }
    return 0;
}

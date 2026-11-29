# Created by Eddie Ho at 2026/11/28 17:41
# leetgo: 1.5.2
# https://leetcode.com/problems/process-restricted-friend-requests/

from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    class UnionFind:
        def __init__(self, n: int):
            self.parent = list(range(n))
            self.rank = [0] * n

        def find(self, x: int) -> int:
            if self.parent[x] != x:
                self.parent[x] = self.find(self.parent[x])
            return self.parent[x]

        def union(self, x: int, y: int) -> bool:
            rootX = self.find(x)
            rootY = self.find(y)

            if rootX == rootY:
                return False

            if self.rank[rootX] < self.rank[rootY]:
                self.parent[rootX] = rootY
            elif self.rank[rootX] > self.rank[rootY]:
                self.parent[rootY] = rootX
            else:
                self.parent[rootY] = rootX
                self.rank[rootX] += 1
            return True

        def connected(self, x: int, y: int) -> bool:
            return self.find(x) == self.find(y)

    def friendRequests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]]
    ) -> list[bool]:
        uf = self.UnionFind(n)
        ans = [True] * len(requests)
        for i, res in enumerate(requests):
            a, b = res
            rootA = uf.find(a)
            rootB = uf.find(b)
            for x, y in restrictions:
                if (uf.find(x) == rootA and uf.find(y) == rootB) or (
                    uf.find(x) == rootB and uf.find(y) == rootA
                ):
                    ans[i] = False
                    break
            else:
                uf.union(a, b)
        return ans


# @lc code=end

if __name__ == "__main__":
    n: int = deserialize("int", read_line())
    restrictions: List[List[int]] = deserialize("List[List[int]]", read_line())
    requests: List[List[int]] = deserialize("List[List[int]]", read_line())
    ans = Solution().friendRequests(n, restrictions, requests)
    print("\noutput:", serialize(ans, "boolean[]"))

# Created by Eddie Ho at 2026/12/03 14:05
# leetgo: 1.5.2
# https://leetcode.com/problems/sort-items-by-groups-respecting-dependencies/

import collections
from typing import *

from leetgo_py import *

# @lc code=begin


class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        def topologicalSort(graph: List[List[int]], indegree: List[int]) -> List[int]:
            visited = []
            stack = [node for node in range(len(graph)) if indegree[node] == 0]
            while stack:
                cur = stack.pop()
                visited.append(cur)
                for neig in graph[cur]:
                    indegree[neig] -= 1
                    if indegree[neig] == 0:
                        stack.append(neig)
            return visited if len(visited) == len(graph) else []

        groupId = m
        for i in range(n):
            if group[i] == -1:
                group[i] = groupId
                groupId += 1

        itemGraph = [[] for _ in range(n)]
        itemIndegree = [0] * n
        groupGraph = [[] for _ in range(groupId)]
        groupIndegree = [0] * groupId

        for cur in range(n):
            for prev in beforeItems[cur]:
                itemGraph[prev].append(cur)
                itemIndegree[cur] += 1

                if group[cur] != group[prev]:
                    groupGraph[group[prev]].append(group[cur])
                    groupIndegree[group[cur]] += 1

        itemOrder = topologicalSort(itemGraph, itemIndegree)
        groupOrder = topologicalSort(groupGraph, groupIndegree)

        if not itemOrder or not groupOrder:
            return []

        orderedGroups = collections.defaultdict(list)
        for item in itemOrder:
            orderedGroups[group[item]].append(item)

        ans = []
        for groupIdx in groupOrder:
            ans += orderedGroups[groupIdx]
        return ans


# @lc code=end

if __name__ == "__main__":
    n: int = deserialize("int", read_line())
    m: int = deserialize("int", read_line())
    group: List[int] = deserialize("List[int]", read_line())
    beforeItems: List[List[int]] = deserialize("List[List[int]]", read_line())
    ans = Solution().sortItems(n, m, group, beforeItems)
    print("\noutput:", serialize(ans, "integer[]"))

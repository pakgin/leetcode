# Created by Eddie Ho at 2026/12/29 11:48
# leetgo: 1.5.2
# https://leetcode.com/problems/reverse-nodes-in-k-group/

from typing import *

from leetgo_py import *

# @lc code=begin


# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head:
            return

        l, r = head, head
        vals = []
        for _ in range(k):
            if not r:
                return head
            vals.append(r.val)
            r = r.next

        vals = vals[::-1]
        for i in range(k):
            l.val = vals[i]
            l = l.next

        self.reverseKGroup(r, k)
        return head


# @lc code=end

if __name__ == "__main__":
    head: ListNode = deserialize("ListNode", read_line())
    k: int = deserialize("int", read_line())
    ans = Solution().reverseKGroup(head, k)
    print("\noutput:", serialize(ans, "ListNode"))

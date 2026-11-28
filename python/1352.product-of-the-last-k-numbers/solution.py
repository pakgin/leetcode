# Created by Eddie Ho at 2026/11/24 10:22
# leetgo: 1.5.2
# https://leetcode.com/problems/product-of-the-last-k-numbers/

from typing import *

from leetgo_py import *

# @lc code=begin


class ProductOfNumbers:
    def __init__(self):
        self.prefixs = [1]
        self.size = 0

    def add(self, num: int) -> None:
        if num == 0:
            self.prefixs = [1]
            self.size = 0
        else:
            self.prefixs.append(self.prefixs[self.size] * num)
            self.size += 1

    def getProduct(self, k: int) -> int:
        if k > self.size:
            return 0
        else:
            return self.prefixs[self.size] // self.prefixs[self.size - k]


# Your ProductOfNumbers object will be instantiated and called as such:
# obj = ProductOfNumbers()
# obj.add(num)
# param_2 = obj.getProduct(k)

# @lc code=end

if __name__ == "__main__":
    ops: List[str] = deserialize("List[str]", read_line())
    params = split_array(read_line())
    output = ["null"]

    obj = ProductOfNumbers()

    for i in range(1, len(ops)):
        match ops[i]:
            case "add":
                method_params = split_array(params[i])
                num: int = deserialize("int", method_params[0])
                obj.add(num)
                output.append("null")
            case "getProduct":
                method_params = split_array(params[i])
                k: int = deserialize("int", method_params[0])
                ans = serialize(obj.getProduct(k))
                output.append(ans)

    print("\noutput:", join_array(output))

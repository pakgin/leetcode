# Created by Eddie Ho at 2026/11/30 13:09
# leetgo: 1.5.2
# https://leetcode.com/problems/apply-discount-every-n-orders/


from typing import *

from leetgo_py import *

# @lc code=begin


class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.current = 0
        self.n = n
        self.discount = discount
        self.productPrice = {product: price for product, price in zip(products, prices)}

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.current += 1
        subtotal = 0
        for p, amt in zip(product, amount):
            subtotal += self.productPrice[p] * amt
        return (
            subtotal
            if self.current % self.n != 0
            else subtotal * ((100 - self.discount) / 100)
        )


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)

# @lc code=end

if __name__ == "__main__":
    ops: List[str] = deserialize("List[str]", read_line())
    params = split_array(read_line())
    output = ["null"]

    constructor_params = split_array(params[0])
    n: int = deserialize("int", constructor_params[0])
    discount: int = deserialize("int", constructor_params[1])
    products: List[int] = deserialize("List[int]", constructor_params[2])
    prices: List[int] = deserialize("List[int]", constructor_params[3])
    obj = Cashier(n, discount, products, prices)

    for i in range(1, len(ops)):
        match ops[i]:
            case "getBill":
                method_params = split_array(params[i])
                product: List[int] = deserialize("List[int]", method_params[0])
                amount: List[int] = deserialize("List[int]", method_params[1])
                ans = serialize(obj.getBill(product, amount))
                output.append(ans)

    print("\noutput:", join_array(output))

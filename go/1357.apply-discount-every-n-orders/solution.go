// Created by Eddie Ho at 2026/11/30 13:19
// leetgo: 1.5.2
// https://leetcode.com/problems/apply-discount-every-n-orders/

package main

import (
	"bufio"
	"fmt"
	"os"

	. "github.com/j178/leetgo/testutils/go"
)

// @lc code=begin

type Cashier struct {
	n            int
	Current      int
	Discount     int
	ProductPrice map[int]int
}

func Constructor(n int, discount int, products []int, prices []int) Cashier {
	productPrice := make(map[int]int)
	for i, p := range products {
		productPrice[p] = prices[i]
	}
	return Cashier{n: n, Current: 0, Discount: discount, ProductPrice: productPrice}
}

func (c *Cashier) GetBill(product []int, amount []int) (ans float64) {
	c.Current++
	for i, p := range product {
		ans += float64(c.ProductPrice[p] * amount[i])
	}
	if c.Current%c.n == 0 {
		ans *= float64(100-c.Discount) / 100
	}
	return
}

// @lc code=end

func main() {
	stdin := bufio.NewReader(os.Stdin)
	ops := Deserialize[[]string](ReadLine(stdin))
	params := MustSplitArray(ReadLine(stdin))
	output := make([]string, 0, len(ops))
	output = append(output, "null")

	constructorParams := MustSplitArray(params[0])
	n := Deserialize[int](constructorParams[0])
	discount := Deserialize[int](constructorParams[1])
	products := Deserialize[[]int](constructorParams[2])
	prices := Deserialize[[]int](constructorParams[3])
	obj := Constructor(n, discount, products, prices)

	for i := 1; i < len(ops); i++ {
		switch ops[i] {
		case "getBill":
			methodParams := MustSplitArray(params[i])
			product := Deserialize[[]int](methodParams[0])
			amount := Deserialize[[]int](methodParams[1])
			ans := Serialize(obj.GetBill(product, amount))
			output = append(output, ans)
		}
	}
	fmt.Println("\noutput:", JoinArray(output))
}

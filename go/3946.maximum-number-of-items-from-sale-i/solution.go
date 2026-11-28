// Created by Eddie Ho at 2026/11/27 01:57
// leetgo: 1.5.2
// https://leetcode.com/problems/maximum-number-of-items-from-sale-i/

package main

import (
	"bufio"
	"fmt"
	"os"

	. "github.com/j178/leetgo/testutils/go"
)

// @lc code=begin

func maximumSaleItems(items [][]int, budget int) (ans int) {
	f := make([]int, budget+1)
	mn := items[0][1]
	for _, item := range items {
		factor, price := item[0], item[1]
		mn = min(mn, price)
		cnt := 0
		for _, other := range items {
			if other[0]%factor == 0 {
				cnt++
			}
		}
		for j := budget; j >= price; j-- {
			f[j] = max(f[j], f[j-price]+cnt)
		}
	}
	for j := 0; j <= budget; j++ {
		ans = max(ans, f[j]+(budget-j)/mn)
	}
	return
}

// @lc code=end

func main() {
	stdin := bufio.NewReader(os.Stdin)
	items := Deserialize[[][]int](ReadLine(stdin))
	budget := Deserialize[int](ReadLine(stdin))
	ans := maximumSaleItems(items, budget)

	fmt.Println("\noutput:", Serialize(ans))
}

// Created by Eddie Ho at 2026/12/10 09:38
// leetgo: 1.5.2
// https://leetcode.com/problems/replace-elements-in-an-array/

package main

import (
	"bufio"
	"fmt"
	"os"

	. "github.com/j178/leetgo/testutils/go"
)

// @lc code=begin

func arrayChange(nums []int, operations [][]int) (ans []int) {
	hm := make(map[int]int)
	for i, num := range nums {
		hm[num] = i
	}
	for _, op := range operations {
		old, new := op[0], op[1]
		if idx, ok := hm[old]; ok {
			delete(hm, old)
			hm[new] = idx
		}
	}
	ans = make([]int, len(nums))
	for num, idx := range hm {
		ans[idx] = num
	}
	return
}

// @lc code=end

func main() {
	stdin := bufio.NewReader(os.Stdin)
	nums := Deserialize[[]int](ReadLine(stdin))
	operations := Deserialize[[][]int](ReadLine(stdin))
	ans := arrayChange(nums, operations)

	fmt.Println("\noutput:", Serialize(ans))
}

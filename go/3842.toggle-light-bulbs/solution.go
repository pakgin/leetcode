// Created by Eddie Ho at 2026/12/25 16:53
// leetgo: 1.5.2
// https://leetcode.com/problems/toggle-light-bulbs/

package main

import (
	"bufio"
	"fmt"
	"os"
	"slices"

	. "github.com/j178/leetgo/testutils/go"
)

// @lc code=begin

func toggleLightBulbs(bulbs []int) (ans []int) {
	cnt := make(map[int]int)
	for _, b := range bulbs {
		cnt[b]++
	}

	for k, v := range cnt {
		if v%2 != 0 {
			ans = append(ans, k)
		}
	}
	slices.Sort(ans)
	return
}

// @lc code=end

func main() {
	stdin := bufio.NewReader(os.Stdin)
	bulbs := Deserialize[[]int](ReadLine(stdin))
	ans := toggleLightBulbs(bulbs)

	fmt.Println("\noutput:", Serialize(ans))
}

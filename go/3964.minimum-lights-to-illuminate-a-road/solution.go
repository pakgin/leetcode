// Created by Eddie Ho at 2026/12/28 12:54
// leetgo: 1.5.2
// https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/

package main

import (
	"bufio"
	"fmt"
	"os"

	. "github.com/j178/leetgo/testutils/go"
)

// @lc code=begin

func minLights(lights []int) (ans int) {
	n := len(lights)
	diff := make([]int, n+1)

	for i, v := range lights {
		if v > 0 {
			diff[max(0, i-v)]++
			diff[min(n-1, i+v)+1]--
		}
	}

	for cur, skip, i := 0, -1, 0; i < n; i++ {
		cur += diff[i]
		if cur == 0 && i > skip {
			ans++
			skip = i + 2
		}
	}
	return
}

// @lc code=end

func main() {
	stdin := bufio.NewReader(os.Stdin)
	lights := Deserialize[[]int](ReadLine(stdin))
	ans := minLights(lights)

	fmt.Println("\noutput:", Serialize(ans))
}

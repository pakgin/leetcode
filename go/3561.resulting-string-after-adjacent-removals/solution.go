// Created by Eddie Ho at 2026/12/05 00:11
// leetgo: 1.5.2
// https://leetcode.com/problems/resulting-string-after-adjacent-removals/

package main

import (
	"bufio"
	"fmt"
	"math"
	"os"

	. "github.com/j178/leetgo/testutils/go"
)

// @lc code=begin

func resultingString(s string) string {
	st := make([]rune, 0)
	for _, ch := range s {
		if len(st) > 0 {
			diff := int(math.Abs(float64(st[len(st)-1] - ch)))
			if diff == 1 || diff == 25 {
				st = st[:len(st)-1]
				continue
			}
		}
		st = append(st, ch)
	}
	return string(st)
}

// @lc code=end

func main() {
	stdin := bufio.NewReader(os.Stdin)
	s := Deserialize[string](ReadLine(stdin))
	ans := resultingString(s)

	fmt.Println("\noutput:", Serialize(ans))
}

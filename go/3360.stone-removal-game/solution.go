// Created by Eddie Ho at 2026/11/25 18:15
// leetgo: 1.5.2
// https://leetcode.com/problems/stone-removal-game/

package main

import (
	"bufio"
	"fmt"
	"os"

	. "github.com/j178/leetgo/testutils/go"
)

// @lc code=begin

func canAliceWin(n int) bool {
	aliceLose := n < 10 || (n >= 19 && n < 27) || (n >= 34 && n < 40) || (n >= 45 && n < 49)
	return !aliceLose
}

// @lc code=end

func main() {
	stdin := bufio.NewReader(os.Stdin)
	n := Deserialize[int](ReadLine(stdin))
	ans := canAliceWin(n)

	fmt.Println("\noutput:", Serialize(ans))
}

// Created by Eddie Ho at 2026/12/04 13:48
// leetgo: 1.5.2
// https://leetcode.com/problems/first-matching-character-from-both-ends/

package main

import (
	"bufio"
	"fmt"
	"os"

	. "github.com/j178/leetgo/testutils/go"
)

// @lc code=begin

func firstMatchingIndex(s string) (ans int) {
	ans = -1
	n := len(s)
	for i, ch := range s {
		if ch == rune(s[n-i-1]) {
			ans = i
			return
		}
	}
	return
}

// @lc code=end

func main() {
	stdin := bufio.NewReader(os.Stdin)
	s := Deserialize[string](ReadLine(stdin))
	ans := firstMatchingIndex(s)

	fmt.Println("\noutput:", Serialize(ans))
}

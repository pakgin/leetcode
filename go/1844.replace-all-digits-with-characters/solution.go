// Created by Eddie Ho at 2026/12/13 11:44
// leetgo: 1.5.2
// https://leetcode.com/problems/replace-all-digits-with-characters/

package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
	"unicode"

	. "github.com/j178/leetgo/testutils/go"
)

// @lc code=begin

func replaceDigits(s string) string {
	var ans strings.Builder
	for i, ch := range s {
		if unicode.IsDigit(ch) {
			num, err := strconv.Atoi(string(ch))
			if err != nil {
				continue
			}
			ans.WriteRune(rune(s[i-1]) + int32(num))
		} else {
			ans.WriteRune(ch)
		}
	}
	return ans.String()
}

// @lc code=end

func main() {
	stdin := bufio.NewReader(os.Stdin)
	s := Deserialize[string](ReadLine(stdin))
	ans := replaceDigits(s)

	fmt.Println("\noutput:", Serialize(ans))
}

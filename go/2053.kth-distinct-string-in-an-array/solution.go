// Created by Eddie Ho at 2026/12/30 12:08
// leetgo: 1.5.2
// https://leetcode.com/problems/kth-distinct-string-in-an-array/

package main

import (
	"bufio"
	"fmt"
	"os"

	. "github.com/j178/leetgo/testutils/go"
)

// @lc code=begin

func kthDistinct(arr []string, k int) string {
	cnt := make(map[string]int)
	for _, s := range arr {
		cnt[s]++
	}

	for i, x := 0, 0; i < len(arr); i++ {
		if cnt[arr[i]] == 1 {
			x++
		}
		if x == k {
			return arr[i]
		}
	}

	return ""
}

// @lc code=end

func main() {
	stdin := bufio.NewReader(os.Stdin)
	arr := Deserialize[[]string](ReadLine(stdin))
	k := Deserialize[int](ReadLine(stdin))
	ans := kthDistinct(arr, k)

	fmt.Println("\noutput:", Serialize(ans))
}

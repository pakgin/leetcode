// Created by Eddie Ho at 2026/11/30 22:15
// leetgo: 1.5.2
// https://leetcode.com/problems/ugly-number-iii/

package main

import (
	"bufio"
	"fmt"
	"os"

	. "github.com/j178/leetgo/testutils/go"
)

// @lc code=begin

func nthUglyNumber(n int, a int, b int, c int) (ans int) {
	aa, bb, cc := int64(a), int64(b), int64(c)
	lab := lcm(aa, bb)
	lac := lcm(aa, cc)
	lbc := lcm(bb, cc)
	labc := lcm(lab, cc)

	lo, hi := int64(0), int64(2000000000)
	for lo < hi {
		mid := (lo + hi) / 2
		if countUgly(mid, aa, bb, cc, lab, lac, lbc, labc) >= int64(n) {
			hi = mid
		} else {
			lo = mid + 1
		}
	}
	ans = int(lo)

	return
}

func countUgly(x, a, b, c, lab, lac, lbc, labc int64) int64 {
	return x/a + x/b + x/c - x/lab - x/lac - x/lbc + x/labc
}

func lcm(x, y int64) int64 {
	return x / gcd(x, y) * y
}

func gcd(x, y int64) int64 {
	for y != 0 {
		x, y = y, x%y
	}
	return x
}

// @lc code=end

func main() {
	stdin := bufio.NewReader(os.Stdin)
	n := Deserialize[int](ReadLine(stdin))
	a := Deserialize[int](ReadLine(stdin))
	b := Deserialize[int](ReadLine(stdin))
	c := Deserialize[int](ReadLine(stdin))
	ans := nthUglyNumber(n, a, b, c)

	fmt.Println("\noutput:", Serialize(ans))
}

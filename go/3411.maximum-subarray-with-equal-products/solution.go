// Created by Eddie Ho at 2026/11/23 17:03
// leetgo: 1.5.2
// https://leetcode.com/problems/maximum-subarray-with-equal-products/

package main

import (
	"bufio"
	"fmt"
	"math"
	"os"

	. "github.com/j178/leetgo/testutils/go"
)

// @lc code=begin

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func gcdAll(nums []int) int {
	if len(nums) == 0 {
		return 0
	}
	result := nums[0]
	for _, n := range nums[1:] {
		result = gcd(result, n)
	}
	return result
}

func lcm(a, b int) int {
	if a == 0 || b == 0 {
		return 0
	}
	res := (a / gcd(a, b)) * b
	if res < 0 {
		return -res
	}
	return res
}

func lcmAll(nums []int) int {
	if len(nums) == 0 {
		return 0
	}
	result := nums[0]
	for _, n := range nums[1:] {
		result = lcm(result, n)
	}
	return result
}

func prod(nums []int) int {
	if len(nums) == 0 {
		return 0
	}
	result := nums[0]
	for _, n := range nums[1:] {
		result = result * n
	}
	return result
}

func maxLength(nums []int) (ans int) {
	n := len(nums)
	for i := range n {
		for j := i + 1; j <= n; j++ {
			prod, gcd, lcm := prod(nums[i:j]), gcdAll(nums[i:j]), lcmAll(nums[i:j])
			if prod == (gcd * lcm) {
				ans = int(math.Max(float64(ans), float64(j-i)))
			}
		}
	}
	return
}

// @lc code=end

func main() {
	stdin := bufio.NewReader(os.Stdin)
	nums := Deserialize[[]int](ReadLine(stdin))
	ans := maxLength(nums)

	fmt.Println("\noutput:", Serialize(ans))
}

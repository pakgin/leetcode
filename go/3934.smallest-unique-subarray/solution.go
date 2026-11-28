// Created by Eddie Ho at 2026/11/24 17:37
// leetgo: 1.5.2
// https://leetcode.com/problems/smallest-unique-subarray/

package main

import (
	"bufio"
	"fmt"
	"math"
	"os"

	. "github.com/j178/leetgo/testutils/go"
)

// @lc code=begin

func smallestUniqueSubarray(nums []int) (ans int) {
	left, right := 0, len(nums)+1
	for left < right {
		found := false
		mid := (left + right) / 2
		hashes := rollingHashSubarrays(nums, mid)
		for _, freq := range hashes {
			if freq == 1 {
				ans = mid
				found = true
			}
		}

		if found {
			right = mid
		} else {
			left = mid + 1
		}
	}

	// for k := 0; k <= len(nums); k++ {
	// 	hashes := rollingHashSubarrays(nums, k)
	// 	for _, freq := range hashes {
	// 		if freq == 1 {
	// 			ans = k
	// 			return
	// 		}
	// 	}
	// }
	return
}

func rollingHashSubarrays(nums []int, k int) map[int]int {
	n := len(nums)
	if k > n || k <= 0 {
		return map[int]int{}
	}

	base, mod := int(math.Pow10(5)+3), int(math.Pow10(9)+7)
	highPower := 1
	for range k - 1 {
		highPower = highPower * base % mod
	}

	currentHash := 0
	for i := range k {
		currentHash = (currentHash*base + nums[i]) % mod
	}

	hashes := map[int]int{currentHash: 1}
	for i := k; i < n; i++ {
		leadingTerm := (nums[i-k] * highPower) % mod
		currentHash = (currentHash - leadingTerm + mod) % mod
		currentHash = (currentHash*base + nums[i]) % mod
		hashes[currentHash]++
	}
	return hashes
}

// @lc code=end

func main() {
	stdin := bufio.NewReader(os.Stdin)
	nums := Deserialize[[]int](ReadLine(stdin))
	ans := smallestUniqueSubarray(nums)

	fmt.Println("\noutput:", Serialize(ans))
}

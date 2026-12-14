// Created by Eddie Ho at 2026/12/13 18:50
// leetgo: 1.5.2
// https://leetcode.com/problems/count-fertile-pyramids-in-a-land/

package main

import (
	"bufio"
	"fmt"
	"os"

	. "github.com/j178/leetgo/testutils/go"
)

// @lc code=begin

func countPyramids(grid [][]int) (ans int) {
	m, n := len(grid), len(grid[0])
	f := make([][]int, m)
	for i := range m {
		f[i] = make([]int, n)
	}

	ans = 0
	for i := m - 1; i >= 0; i-- {
		for j := range n {
			if grid[i][j] == 0 {
				f[i][j] = -1
			} else if i == m-1 || j == 0 || j == n-1 {
				f[i][j] = 0
			} else {
				f[i][j] = min(f[i+1][j-1], f[i+1][j], f[i+1][j+1]) + 1
				ans += f[i][j]
			}
		}
	}

	for i := range m {
		for j := range n {
			if grid[i][j] == 0 {
				f[i][j] = -1
			} else if i == 0 || j == 0 || j == n-1 {
				f[i][j] = 0
			} else {
				f[i][j] = min(f[i-1][j-1], f[i-1][j], f[i-1][j+1]) + 1
				ans += f[i][j]
			}
		}
	}

	return
}

// @lc code=end

func main() {
	stdin := bufio.NewReader(os.Stdin)
	grid := Deserialize[[][]int](ReadLine(stdin))
	ans := countPyramids(grid)

	fmt.Println("\noutput:", Serialize(ans))
}

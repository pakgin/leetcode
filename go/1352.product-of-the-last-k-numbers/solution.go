// Created by Eddie Ho at 2026/11/24 00:08
// leetgo: 1.5.2
// https://leetcode.com/problems/product-of-the-last-k-numbers/

package main

import (
	"bufio"
	"fmt"
	"os"

	. "github.com/j178/leetgo/testutils/go"
)

// @lc code=begin

type ProductOfNumbers struct {
	prefixs []int
	size    int
}

func Constructor() ProductOfNumbers {
	return ProductOfNumbers{prefixs: []int{1}}
}

func (p *ProductOfNumbers) Add(num int) {
	if num == 0 {
		p.prefixs = []int{1}
		p.size = 0
	} else {
		p.prefixs = append(p.prefixs, p.prefixs[p.size]*num)
		p.size++
	}

}

func (p *ProductOfNumbers) GetProduct(k int) (ans int) {
	if k > p.size {
		ans = 0
	} else {
		ans = p.prefixs[p.size] / p.prefixs[p.size-k]
	}
	return
}

// @lc code=end

func main() {
	stdin := bufio.NewReader(os.Stdin)
	ops := Deserialize[[]string](ReadLine(stdin))
	params := MustSplitArray(ReadLine(stdin))
	output := make([]string, 0, len(ops))
	output = append(output, "null")

	obj := Constructor()

	for i := 1; i < len(ops); i++ {
		switch ops[i] {
		case "add":
			methodParams := MustSplitArray(params[i])
			num := Deserialize[int](methodParams[0])
			obj.Add(num)
			output = append(output, "null")
		case "getProduct":
			methodParams := MustSplitArray(params[i])
			k := Deserialize[int](methodParams[0])
			ans := Serialize(obj.GetProduct(k))
			output = append(output, ans)
		}
	}
	fmt.Println("\noutput:", JoinArray(output))
}

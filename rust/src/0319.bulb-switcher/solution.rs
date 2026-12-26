// Created by Eddie Ho at 2026/12/24 16:48
// leetgo: 1.5.2
// https://leetcode.com/problems/bulb-switcher/

use anyhow::Result;
use leetgo_rs::*;

struct Solution;

// @lc code=begin

impl Solution {
    pub fn bulb_switch(n: i32) -> i32 {
        return (n as f32).sqrt() as i32;
    }
}

// @lc code=end

fn main() -> Result<()> {
    let n = deserialize::<i32>(&read_line()?)?;
    let ans: i32 = Solution::bulb_switch(n);

    println!("\noutput: {}", serialize(ans)?);
    Ok(())
}

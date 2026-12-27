// Created by Eddie Ho at 2026/12/26 23:49
// leetgo: 1.5.2
// https://leetcode.com/problems/traffic-signal-color/

use anyhow::Result;
use leetgo_rs::*;

struct Solution;

// @lc code=begin

impl Solution {
    pub fn traffic_signal(timer: i32) -> String {
        match timer {
            0 => "Green",
            30 => "Orange",
            31..=90 => "Red",
            _ => "Invalid",
        }
        .to_string()
    }
}

// @lc code=end

fn main() -> Result<()> {
    let timer = deserialize::<i32>(&read_line()?)?;
    let ans: String = Solution::traffic_signal(timer);

    println!("\noutput: {}", serialize(ans)?);
    Ok(())
}

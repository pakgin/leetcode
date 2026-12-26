// Created by Eddie Ho at 2026/12/25 16:56
// leetgo: 1.5.2
// https://leetcode.com/problems/toggle-light-bulbs/

use anyhow::Result;
use leetgo_rs::*;

struct Solution;

// @lc code=begin
use std::collections::HashMap;

impl Solution {
    pub fn toggle_light_bulbs(bulbs: Vec<i32>) -> Vec<i32> {
        let mut hm: HashMap<i32, i32> = HashMap::new();
        let mut ans: Vec<i32> = Vec::new();

        for bulb in bulbs.iter() {
            *hm.entry(*bulb).or_insert(0) += 1;
        }

        for (k, v) in hm.iter() {
            if v % 2 != 0 {
                ans.push(*k);
            }
        }
        ans.sort();
        ans
    }
}

// @lc code=end

fn main() -> Result<()> {
    let bulbs = deserialize::<Vec<i32>>(&read_line()?)?;
    let ans: Vec<i32> = Solution::toggle_light_bulbs(bulbs);

    println!("\noutput: {}", serialize(ans)?);
    Ok(())
}

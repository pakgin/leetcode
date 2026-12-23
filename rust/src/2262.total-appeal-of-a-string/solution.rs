// Created by Eddie Ho at 2026/12/23 14:04
// leetgo: 1.5.2
// https://leetcode.com/problems/total-appeal-of-a-string/

use anyhow::Result;
use leetgo_rs::*;

struct Solution;

// @lc code=begin

impl Solution {
    pub fn appeal_sum(s: String) -> i64 {
        let mut last: Vec<i64> = vec![-1; 26];
        let mut ans: i64 = 0;
        let n = s.len() as i64;
        for (i, ch) in s.chars().enumerate() {
            let i = i as i64;
            let j = (ch as u8 - b'a') as usize;
            ans += (i - last[j]) * (n - i);
            last[j] = i;
        }
        ans
    }
}

// @lc code=end

fn main() -> Result<()> {
    let s = deserialize::<String>(&read_line()?)?;
    let ans: i64 = Solution::appeal_sum(s);

    println!("\noutput: {}", serialize(ans)?);
    Ok(())
}

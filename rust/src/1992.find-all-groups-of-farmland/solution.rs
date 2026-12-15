// Created by Eddie Ho at 2026/12/14 21:17
// leetgo: 1.5.2
// https://leetcode.com/problems/find-all-groups-of-farmland/

use anyhow::Result;
use leetgo_rs::*;

struct Solution;

// @lc code=begin

impl Solution {
    pub fn find_farmland(mut land: Vec<Vec<i32>>) -> Vec<Vec<i32>> {
        let m = land.len();
        let n = land[0].len();
        let mut res = Vec::new();

        for row1 in 0..m {
            for col1 in 0..n {
                if land[row1][col1] != 0 {
                    let mut x = row1;
                    let mut y = col1;

                    while x < m && land[x][col1] != 0 {
                        y = col1;
                        while y < n && land[x][y] != 0 {
                            land[x][y] = 0;
                            y += 1;
                        }
                        x += 1;
                    }

                    res.push(vec![
                        row1 as i32,
                        col1 as i32,
                        (x - 1) as i32,
                        (y - 1) as i32,
                    ]);
                }
            }
        }

        res
    }
}

// @lc code=end

fn main() -> Result<()> {
    let land = deserialize::<Vec<Vec<i32>>>(&read_line()?)?;
    let ans: Vec<Vec<i32>> = Solution::find_farmland(land);

    println!("\noutput: {}", serialize(ans)?);
    Ok(())
}

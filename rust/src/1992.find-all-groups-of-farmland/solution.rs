// Created by Eddie Ho at 2026/12/14 21:17
// leetgo: 1.5.2
// https://leetcode.com/problems/find-all-groups-of-farmland/

use anyhow::Result;
use leetgo_rs::*;

struct Solution;

// @lc code=begin
use std::cmp::max;
use std::collections::{HashSet, VecDeque};

impl Solution {
    pub fn find_farmland(land: Vec<Vec<i32>>) -> Vec<Vec<i32>> {
        let n = land.len();
        let m = land[0].len();
        let mut seen = HashSet::<(i32, i32)>::new();
        let mut ans = Vec::<Vec<i32>>::new();

        const DIRS: [(i32, i32); 4] = [(-1, 0), (1, 0), (0, -1), (0, 1)];

        for i in 0..n {
            for j in 0..m {
                if land[i][j] == 1 && !seen.contains(&(i as i32, j as i32)) {
                    seen.insert((i as i32, j as i32));
                    let mut q = VecDeque::<(i32, i32)>::new();
                    q.push_back((i as i32, j as i32));
                    let (mut bi, mut bj) = (i as i32, j as i32);
                    while let Some((x, y)) = q.pop_front() {
                        bi = max(bi, x);
                        bj = max(bj, y);
                        for (dx, dy) in DIRS.iter() {
                            let (nx, ny) = (x + dx, y + dy);
                            if 0 <= nx
                                && nx < n as i32
                                && 0 <= ny
                                && ny < m as i32
                                && land[nx as usize][ny as usize] == 1
                                && !seen.contains(&(nx, ny))
                            {
                                seen.insert((nx, ny));
                                q.push_back((nx, ny));
                            }
                        }
                    }
                    ans.push(vec![i as i32, j as i32, bi, bj]);
                }
            }
        }

        ans
    }
}

// @lc code=end

fn main() -> Result<()> {
    let land = deserialize::<Vec<Vec<i32>>>(&read_line()?)?;
    let ans: Vec<Vec<i32>> = Solution::find_farmland(land);

    println!("\noutput: {}", serialize(ans)?);
    Ok(())
}

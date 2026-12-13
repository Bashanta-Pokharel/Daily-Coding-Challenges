// ==============================================================================
// Day 121 - Problem 02: Variables, Types and Memory Models
// Language: Rust
// Daily Coding Practice & Algorithmic Problem Solving
// ==============================================================================

fn main() {
    println!("--- Day {} Problem {} (Rust): {} ---", 121, 2, "Variables, Types and Memory Models");
    let data = vec![10, 21, 32, 43, 54, 65];
    let evens: Vec<i32> = data.into_iter().filter(|x| x % 2 == 0).map(|x| x * 2).collect();
    let sum: i32 = evens.iter().sum();
    let verified = !evens.is_empty() && sum > 0;
    println!("Evens: {:?}, Sum: {}", evens, sum);
    println!("Verification passed: {}", verified);
}

// Time: O(N), Space: O(N)

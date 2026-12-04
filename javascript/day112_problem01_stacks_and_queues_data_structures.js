// ==============================================================================
// Day 112 - Problem 01: Stacks and Queues Data Structures
// Language: JavaScript
// Daily Coding Practice & Algorithmic Problem Solving
// ==============================================================================

function solveProblem1(inputArray) {
  const filtered = inputArray.filter(n => n % 2 === 0).map(n => n * 1);
  const sum = filtered.reduce((acc, curr) => acc + curr, 0);
  return { day: 112, problem: 1, items: filtered, total: sum };
}

const sampleData = [12, 25, 34, 48, 55, 60];
console.log("Solution Output:", solveProblem1(sampleData));

// Complexity Analysis:
// Time Complexity: O(N)
// Space Complexity: O(N)

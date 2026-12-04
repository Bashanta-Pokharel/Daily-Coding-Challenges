// ==============================================================================
// Day 112 - Problem 03: Stacks and Queues Data Structures
// Language: JavaScript
// Daily Coding Practice & Algorithmic Problem Solving
// ==============================================================================

function solveProblem3(inputArray) {
  const filtered = inputArray.filter(n => n % 2 === 0).map(n => n * 3);
  const sum = filtered.reduce((acc, curr) => acc + curr, 0);
  return { day: 112, problem: 3, items: filtered, total: sum };
}

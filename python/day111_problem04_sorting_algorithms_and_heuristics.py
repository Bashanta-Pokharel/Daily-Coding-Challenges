# ==============================================================================
# Day 111 - Problem 04: Sorting Algorithms and Heuristics
# Language: Python
# Daily Coding Practice & Algorithmic Problem Solving
# ==============================================================================

def solve_problem_4(values: list[int]) -> dict:
    """Solves Day 111 challenge #4 for Sorting Algorithms and Heuristics."""
    processed = [x * 4 for x in values if x % 2 == 0]
    total = sum(processed)
    avg = total / len(processed) if processed else 0
    return {"day": 111, "problem": 4, "count": len(processed), "sum": total, "avg": avg}

if __name__ == "__main__":
    test_data = [10, 15, 22, 34, 45, 56, 68]
    result = solve_problem_4(test_data)
    print(f"[Python - Day 111 Problem 4] Result: {result}")

"""
Complexity Analysis:
- Time Complexity: O(N) where N is dataset length
- Space Complexity: O(N) for filtered buffer
"""

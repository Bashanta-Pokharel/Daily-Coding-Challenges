# ==============================================================================
# Day 111 - Problem 01: Sorting Algorithms and Heuristics
# Language: Python
# Daily Coding Practice & Algorithmic Problem Solving
# ==============================================================================

def solve_problem_1(values: list[int]) -> dict:
    """Solves Day 111 challenge #1 for Sorting Algorithms and Heuristics."""
    processed = [x * 1 for x in values if x % 2 == 0]
    total = sum(processed)
    avg = total / len(processed) if processed else 0
    return {"day": 111, "problem": 1, "count": len(processed), "sum": total, "avg": avg}

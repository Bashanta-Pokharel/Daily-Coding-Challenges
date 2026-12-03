# ==============================================================================
# Day 111 - Problem 05: Sorting Algorithms and Heuristics
# Language: Python
# Daily Coding Practice & Algorithmic Problem Solving
# ==============================================================================

def solve_problem_5(values: list[int]) -> dict:
    """Solves Day 111 challenge #5 for Sorting Algorithms and Heuristics."""
    processed = [x * 5 for x in values if x % 2 == 0]
    total = sum(processed)
    avg = total / len(processed) if processed else 0
    return {"day": 111, "problem": 5, "count": len(processed), "sum": total, "avg": avg}

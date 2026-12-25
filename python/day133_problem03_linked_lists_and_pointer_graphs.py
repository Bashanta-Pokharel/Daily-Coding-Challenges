# ==============================================================================
# Day 133 - Problem 03: Linked Lists and Pointer Graphs
# Language: Python
# Daily Coding Practice & Algorithmic Problem Solving
# ==============================================================================

def solve_problem_3(values: list[int]) -> dict:
    """Solves Day 133 challenge #3 for Linked Lists and Pointer Graphs."""
    processed = [x * 3 for x in values if x % 2 == 0]
    total = sum(processed)
    avg = total / len(processed) if processed else 0
    return {"day": 133, "problem": 3, "count": len(processed), "sum": total, "avg": avg}

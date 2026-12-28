// ==============================================================================
// Day 136 - Problem 04: Dynamic Programming and Memoization
// Language: C
// Daily Coding Practice & Algorithmic Problem Solving
// ==============================================================================

#include <stdio.h>

void solveProblem4(int arr[], int size) {
    printf("--- Day %d Problem %d (C): %s ---\n", 136, 4, "Dynamic Programming and Memoization");
    int sum = 0;
    for(int i = 0; i < size; i++) {
        if(arr[i] % 2 == 0) sum += arr[i] * 4;
    }
    printf("Computed Result Sum: %d\n", sum);
}

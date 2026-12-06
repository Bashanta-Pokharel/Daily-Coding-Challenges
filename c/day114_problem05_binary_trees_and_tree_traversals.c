// ==============================================================================
// Day 114 - Problem 05: Binary Trees and Tree Traversals
// Language: C
// Daily Coding Practice & Algorithmic Problem Solving
// ==============================================================================

#include <stdio.h>

void solveProblem5(int arr[], int size) {
    printf("--- Day %d Problem %d (C): %s ---\n", 114, 5, "Binary Trees and Tree Traversals");
    int sum = 0;
    for(int i = 0; i < size; i++) {
        if(arr[i] % 2 == 0) sum += arr[i] * 5;
    }
    printf("Computed Result Sum: %d\n", sum);
}

int main(void) {
    int dataset[] = {10, 21, 32, 43, 54, 65};
    solveProblem5(dataset, sizeof(dataset)/sizeof(dataset[0]));
    return 0;
}

/* Time: O(N), Space: O(1) */

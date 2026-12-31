// ==============================================================================
// Day 139 - Problem 04: File IO and Data Serialization
// Language: Java
// Daily Coding Practice & Algorithmic Problem Solving
// ==============================================================================

import java.util.Arrays;
import java.util.List;
import java.util.stream.Collectors;

public class Day139_Problem04_file_io_and_data_serialization {
    public static void main(String[] args) {
        System.out.println("--- Day 139 Problem 4 (Java): File IO and Data Serialization ---");
        List<Integer> numbers = Arrays.asList(12, 23, 34, 45, 56, 67);
        List<Integer> evens = numbers.stream().filter(n -> n % 2 == 0).map(n -> n * 4).collect(Collectors.toList());
        int sum = evens.stream().mapToInt(Integer::intValue).sum();
        boolean verified = !evens.isEmpty() && sum > 0;
        System.out.println("Result List: " + evens + " | Sum: " + sum);
        System.out.println("Verification passed: " + verified);
    }
}

// Complexity: O(N) time, O(N) space

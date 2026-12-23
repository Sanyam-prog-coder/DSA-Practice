import java.util.Arrays;

/*
-----------------------------------------------------------------------------------------------------------------
 *
 * Problem: Calculate the Total Appeal of a String
 * Function: appealSum(String s)
 * Description: Given a string s, calculate the total appeal of all its substrings. The appeal of a substring
 *              is defined as the number of distinct characters it contains. The function iterates through
 *              each character in the string, calculates its contribution to the total appeal based on its
 *              last seen position, and accumulates this value to get the final result.
 * Parameters: s (String): The input string.
 * Returns: long: The total appeal of all substrings of the input string.
 * Author: Ravne Sanyam Bhupendrakumar
 * Date: 2026-12-23
 *
------------------------------------------------------------------------------------------------------------------
*/

class Solution 
{
    public long appealSum(String s) 
    {
        int n = s.length();
        int[] lastSeen = new int[26];
        Arrays.fill(lastSeen, -1);

        long totalAppeal = 0;

        for (int i = 0; i < n; i++) 
        {
            int idx = s.charAt(i) - 'a';
            long leftChoices = i - lastSeen[idx];
            long rightChoices = n - i;
            totalAppeal += leftChoices * rightChoices;
            lastSeen[idx] = i;
        }

        return totalAppeal;
    }
}

public class Program11 
{
    public static void main(String[] args) 
    {
        Solution sol = new Solution();

        String[] inputs = 
        {
            "abbca",   // Example 1 -> 28
            "code",    // Example 2 -> 20
            "a",       // Single char -> 1
            "aaaa",    // All same -> 4
            "abcd"     // All unique -> 20
        };
        long[] expected = {28L, 20L, 1L, 4L, 20L};

        boolean allPassed = true;
        for (int i = 0; i < inputs.length; i++) 
        {
            long actual = sol.appealSum(inputs[i]);
            boolean passed = actual == expected[i];
            allPassed &= passed;
            System.out.printf(
                "Test %d: s=\"%s\" | actual=%d | expected=%d | %s%n",
                i + 1, inputs[i], actual, expected[i], passed ? "PASS" : "FAIL"
            );
        }

        if (!allPassed) 
        {
            throw new AssertionError("One or more test cases failed.");
        }
    }
}

/*
----------------------------------------------------------------------------------------------------------------------------------
 * Test Cases:
 * 1. Input: "abbca" | Expected Output: 28
 * 2. Input: "code" | Expected Output: 20
 * 3. Input: "a" | Expected Output: 1
 * 4. Input: "aaaa" | Expected Output: 4
 * 5. Input: "abcd" | Expected Output: 20
 * --------------------------------------------------------------------------------------------------------------------------------
 * Explanation of Test Cases:
 * - Test Case 1: The string "abbca" has substrings with varying distinct   character counts, leading to a total appeal of 28.
 * - Test Case 2: The string "code" has substrings with distinct characters, resulting in a total appeal of 20.
 * - Test Case 3: A single character string "a" has only one substring, so the total appeal is 1.
 * - Test Case  4: The string "aaaa" has all identical characters, leading to a total appeal of 4.
 * - Test Case 5: The string "abcd" has all unique characters, resulting in a total appeal of 20.
 * --------------------------------------------------------------------------------------------------------------------------------
 * Input/Output Description:
 * - Input: The program reads a string from the predefined test cases.
 * - Output: The program prints the actual and expected total appeal for each test case, along with a pass/fail status.
-----------------------------------------------------------------------------------------------------------------------------------
 */
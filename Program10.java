import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

/********************************************************************************************************
 *
 * Problem: Minimize Deletions to Reduce Distinct Characters
 * Function: minDeletion(String s, int k)
 * Description: Given a string s and an integer k, determine the minimum number of deletions required
 *              to ensure that the string contains at most k distinct characters. The function counts the
 *              frequency of each character, sorts these frequencies, and calculates the total deletions
 *              needed by summing the frequencies of the least common characters until only k distinct
 *              characters remain.
 * Parameters: s (String): The input string.
 *             k (int): The maximum number of distinct characters allowed in the string.
 * Returns: int: The minimum number of deletions required to achieve at most k distinct characters.
 * Author: Ravne Sanyam Bhupendrakumar
 * Date: 2026-12-22
 *
 ********************************************************************************************************/

class Program10 
{
    public int minDeletion(String s, int k) 
    {
        int[] counts = new int[26];
        for (int i = 0; i < s.length(); i++) 
        {
            counts[s.charAt(i) - 'a']++;
        }

        List<Integer> freq = new ArrayList<>();
        for (int count : counts) 
        {
            if (count > 0) 
            {
                freq.add(count);
            }
        }

        if (freq.size() <= k) 
        {
            return 0;
        }

        Collections.sort(freq);

        // Delete the (freq.size() - k) least frequent characters
        int deletions = 0;
        int toRemove = freq.size() - k;
        for (int i = 0; i < toRemove; i++) 
        {
            deletions += freq.get(i);
        }

        return deletions;
    }

    private record TestCase(String s, int k, int expected, String note) {}

    public static void main(String[] args) 
    {
        Program10 solver = new Program10();

        List<TestCase> testCases = List.of(
            new TestCase("abc", 2, 1, "Example 1: remove one character ('a', 'b', or 'c')"),
            new TestCase("aabb", 2, 0, "Example 2: already has 2 distinct chars"),
            new TestCase("yyyzz", 1, 2, "Example 3: remove 'z' (freq 2)"),
            new TestCase("aaaa", 1, 0, "Single distinct char, k = 1"),
            new TestCase("aabbcc", 1, 4, "Keep 1 char (freq 2), delete 4 chars"),
            new TestCase("abcdef", 6, 0, "Exact match on distinct count"),
            new TestCase("aabbccddee", 3, 4, "Delete two pairs (freq 2 + 2)"),
            new TestCase("z", 5, 0, "k greater than distinct count")
        );

        for (int i = 0; i < testCases.size(); i++) 
        {
            TestCase tc = testCases.get(i);
            int actual = solver.minDeletion(tc.s(), tc.k());
            String status = (actual == tc.expected()) ? "PASS" : "FAIL";
            System.out.printf(
                "Test %d: [%s] s=\"%s\", k=%d -> actual=%d, expected=%d%n",
                i + 1, status, tc.s(), tc.k(), actual, tc.expected()
            );
        }
    }
}

/********************************************************************************************************
 *
 * Input: The program reads a string and an integer k, then computes the minimum deletions required
 *        to reduce the number of distinct characters in the string to at most k.
 * Output: The program prints the results of the test cases, indicating whether each test passed or
 *         failed, along with the actual and expected results.
 *
 ********************************************************************************************************/

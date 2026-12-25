/********************************************************************************************************
 *
 * Problem Statement: There is a room with n bulbs labeled from 1 to n that are all turned on
 * initially, and four buttons on the wall with the following behaviors:
 *   1. Button 1: Flips the status of all bulbs.
 *   2. Button 2: Flips the status of bulbs with even labels (2, 4, 6, ...).
 *   3. Button 3: Flips the status of bulbs with odd labels (1, 3, 5, ...).
 *   4. Button 4: Flips the status of bulbs with labels j = 3k + 1 for k = 0, 1, 2, ... (1, 4, 7, 10, ...).
 *
 * Given integers n and presses, return the number of different possible bulb statuses after
 * performing exactly `presses` button presses.
 *
 * Function: flipLights
 *   Parameters:
 *     - n (int): Number of bulbs (1 <= n <= 1000).
 *     - presses (int): Exact number of button presses to perform (0 <= presses <= 1000).
 *   Returns:
 *     - int: Count of unique reachable bulb configurations.
 *
 * Time Complexity:  O(1)
 * Space Complexity: O(1)
 *
 * Author: Ravne Sanyam Bhupendrakumar
 * Date:   2026-12-25
 *
 ********************************************************************************************************/

public class Program13 {

    /**
     * Computes the number of distinct bulb states after `presses` button presses.
     * Uses parity/periodicity reduction: the first 3 bulbs determine the pattern,
     * and Button 1 equals Button 2 + Button 3, capping total states at 8.
     */
    public int flipLights(int n, int presses) 
    {
        // Zero presses leaves all bulbs in their initial [on, on, ..., on] state.
        if (presses == 0) 
        {
            return 1;
        }
        // With 1 bulb, any non-zero presses can leave it on or turn it off.
        if (n == 1) 
        {
            return 2;
        }
        // With 2 bulbs, 1 press yields 3 states; 2 or more presses reach all 4 states.
        if (n == 2) 
        {
            return presses == 1 ? 3 : 4;
        }
        // For n >= 3:
        // - 1 press  -> 4 states (Button 1, 2, 3, or 4)
        // - 2 presses -> 7 states (all except Button 4 alone)
        // - 3+ presses -> all 8 states
        if (presses == 1) 
        {
            return 4;
        }
        if (presses == 2) 
        {
            return 7;
        }
        return 8;
    }

    /**
     * Runs sample and edge-case test vectors and prints actual vs. expected results.
     */
    public static void main(String[] args) 
    {
        Program13 sol = new Program13();

        // Each test row is {n, presses, expectedOutput}.
        int[][] tests = 
        {
            {1, 1, 2},       // Example 1
            {2, 1, 3},       // Example 2
            {3, 1, 4},       // Example 3
            {3, 0, 1},       // 0 presses -> all bulbs on
            {2, 2, 4},       // n = 2, 2 presses
            {3, 2, 7},       // n = 3, 2 presses
            {3, 3, 8},       // n = 3, 3+ presses
            {1000, 1000, 8}  // Upper constraint boundary
        };

        for (int[] t : tests) 
        {
            int n = t[0], presses = t[1], expected = t[2];
            int actual = sol.flipLights(n, presses);
            System.out.printf("n=%d, presses=%d -> actual=%d, expected=%d (%s)%n",
                    n, presses, actual, expected, actual == expected ? "PASS" : "FAIL");
        }
    }
}

/********************************************************************************************************
 *
 * Sample Input & Output (main):
 *   n=1, presses=1       -> actual=2, expected=2 (PASS)
 *   n=2, presses=1       -> actual=3, expected=3 (PASS)
 *   n=3, presses=1       -> actual=4, expected=4 (PASS)
 *   n=3, presses=0       -> actual=1, expected=1 (PASS)
 *   n=2, presses=2       -> actual=4, expected=4 (PASS)
 *   n=3, presses=2       -> actual=7, expected=7 (PASS)
 *   n=3, presses=3       -> actual=8, expected=8 (PASS)
 *   n=1000, presses=1000 -> actual=8, expected=8 (PASS)
 *
 * Example 3 Walkthrough (Input: n = 3, presses = 1; Output: 4):
 *   Starting state: [on, on, on]
 *   - Button 1 (all):          [off, off, off]
 *   - Button 2 (even):         [on, off, on]
 *   - Button 3 (odd):          [off, on, off]
 *   - Button 4 (3k + 1 -> 1):  [off, on, on]
 *
 ********************************************************************************************************/

/***************************************************************************************************
 *
 * Problem: Bulb Switcher
 * Function: bulbSwitch
 * Description: Given n bulbs that are initially off, toggle the state of the bulbs in a
 *              specific pattern for n rounds. Determine how many bulbs are on after n rounds.
 * Parameters: n (int): The number of bulbs and rounds.
 * Returns: int: The number of bulbs that are on after n rounds.
 * Author: Ravne Sanyam Bhupendrakumar
 * Date: 2026-12-24
 *
 ***************************************************************************************************/

class Solution {
    public int bulbSwitch(int n) {
        return (int) Math.sqrt(n);
    }
}

public class Program12 {

    private static int simulateBulbSwitch(int n) {
        boolean[] bulbs = new boolean[n]; // false = off, true = on
        for (int roundNum = 1; roundNum <= n; roundNum++) {
            for (int idx = roundNum - 1; idx < n; idx += roundNum) {
                bulbs[idx] = !bulbs[idx];
            }
        }
        int onCount = 0;
        for (boolean bulb : bulbs) {
            if (bulb) {
                onCount++;
            }
        }
        return onCount;
    }

    private static void assertEquals(int expected, int actual, String message) {
        if (expected != actual) {
            throw new AssertionError(message + " (expected=" + expected + ", actual=" + actual + ")");
        }
    }

    public static void main(String[] args) {
        Solution sol = new Solution();

        // Examples
        assertEquals(0, sol.bulbSwitch(0), "Example n=0");
        assertEquals(1, sol.bulbSwitch(1), "Example n=1");
        assertEquals(1, sol.bulbSwitch(3), "Example n=3");

        // Perfect squares and neighbors
        int[][] cases = {
            {2, 1}, {3, 1}, {4, 2}, {8, 2}, {9, 3},
            {15, 3}, {16, 4}, {24, 4}, {25, 5}
        };
        for (int[] c : cases) {
            assertEquals(c[1], sol.bulbSwitch(c[0]), "Case n=" + c[0]);
        }

        // Brute-force simulation check
        for (int n = 0; n <= 200; n++) {
            assertEquals(simulateBulbSwitch(n), sol.bulbSwitch(n), "Mismatch for n=" + n);
        }

        // Large constraints
        assertEquals(31622, sol.bulbSwitch(1_000_000_000), "n=1e9");
        assertEquals(31621, sol.bulbSwitch(31622 * 31622 - 1), "n=31622^2 - 1");
        assertEquals(31622, sol.bulbSwitch(31622 * 31622), "n=31622^2");

        System.out.println("All tests passed.");
    }
}

/***************************************************************************************************
 *
 * Input: n (int): The number of bulbs and rounds.
 * Output: int: The number of bulbs that are on after n rounds.
 *
 ***************************************************************************************************/

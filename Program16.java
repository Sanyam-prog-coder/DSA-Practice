/************************************************************************************************
** 
** Problem: Minimum Additional Bulbs to Illuminate Road
** Function: minLights(int[] lights)
** Description: Computes the minimum number of radius-1 bulbs needed to illuminate all road
**              positions after accounting for existing bulbs using a difference array and greedy
**              interval coverage.
** Parameter: int[] lights - array of length n where lights[i] is the illumination radius at i
** Return: int - minimum number of additional bulbs required
** Auther: Ravne Sanyam Bhupendrakumar
** Date: 28-Dec-2026
**
************************************************************************************************/

class Program16 
{
    public int minLights(int[] lights) 
    { 
        int n = lights.length;
        int[] diff = new int[n + 1];

        // 1. Mark existing bulb coverage with a difference array
        for (int i = 0; i < n; i++) 
        {
            int v = lights[i];
            if (v > 0) {
                int left = Math.max(0, i - v);
                int right = Math.min(n - 1, i + v);
                diff[left]++;
                diff[right + 1]--;
            }
        }

        boolean[] covered = new boolean[n];
        int cur = 0;
        for (int i = 0; i < n; i++) 
        {
            cur += diff[i];
            covered[i] = cur > 0;
        }

        // 2. Greedily place radius-1 bulbs on uncovered positions
        int ans = 0;
        int i = 0;
        while (i < n) {
            if (covered[i]) 
            {
                i++;
                continue;
            }
            ans++;
            // Bulb at min(n - 1, i + 1) covers [i, i + 2] (or [n - 2, n - 1] near the end)
            i += 3;
        }

        return ans;
    }

    public static void main(String[] args) 
    {
        Program16 sol = new Program16();

        int[][] testCases = {
            {0, 0, 0, 0},             // Example 1
            {0, 0, 0, 2, 0},          // Example 2
            {0},                      // Single uncovered bulb
            {5},                      // Single bulb covering all
            {1, 1, 1},                // Already fully covered
            {0, 0, 0, 0, 0, 0},       // 6 uncovered positions -> 2
            {0, 0, 0, 0, 0, 0, 0},    // 7 uncovered positions -> 3
            {100, 0, 0, 0, 0},        // Clamping large radius
            {0, 1, 0, 0, 1, 0}        // Gaps between working bulbs
        };

        int[] expected = {2, 1, 1, 0, 0, 2, 3, 0, 1};

        int passed = 0;
        for (int t = 0; t < testCases.length; t++) 
        {
            int actual = sol.minLights(testCases[t]);
            boolean ok = actual == expected[t];
            if (ok) passed++;
            System.out.printf(
                "Test %d: actual=%d, expected=%d -> %s%n",
                t + 1, actual, expected[t], ok ? "PASS" : "FAIL"
            );
        }

        System.out.printf("Summary: %d/%d passed%n", passed, testCases.length);
    }
}

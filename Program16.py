
#####################################################################################################
##
## Problem: Minimum Additional Bulbs to Illuminate Road
## Function: min_lights(lights: list[int]) -> int
## Description: Computes the minimum number of radius-1 bulbs needed to illuminate all road
##              positions after accounting for existing bulbs using a difference array and greedy
##              interval coverage.
## Parameter: lights: list[int] - array of length n where lights[i] is the illumination radius at i
## Return: int - minimum number of additional bulbs required
## Author: Ravne Sanyam Bhupendrakumar
## Date: 28-Dec-2026
##
#####################################################################################################

class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # 1. Mark existing bulb coverage with a difference array
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                diff[left] += 1
                diff[right + 1] -= 1

        covered = [False] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            covered[i] = cur > 0

        # 2. Greedily place radius-1 bulbs on uncovered positions
        ans = 0
        i = 0
        while i < n:
            if covered[i]:
                i += 1
                continue
            ans += 1
            # Bulb at min(n - 1, i + 1) covers [i, i + 2] (or [n - 2, n - 1] near the end)
            i += 3

        return ans


if __name__ == "__main__":
    sol = Solution()

    test_cases = [
        ([0, 0, 0, 0], 2),              # Example 1
        ([0, 0, 0, 2, 0], 1),           # Example 2
        ([0], 1),                       # Single uncovered bulb
        ([5], 0),                       # Single bulb covering all
        ([1, 1, 1], 0),                 # Already fully covered
        ([0, 0, 0, 0, 0, 0], 2),        # 6 uncovered positions -> 2
        ([0, 0, 0, 0, 0, 0, 0], 3),     # 7 uncovered positions -> 3
        ([100, 0, 0, 0, 0], 0),         # Clamping large radius
        ([0, 1, 0, 0, 1, 0], 1),        # Gaps between working bulbs
    ]

    passed = 0
    for idx, (lights, expected) in enumerate(test_cases, start=1):
        actual = sol.minLights(lights)
        ok = actual == expected
        if ok:
            passed += 1
        status = "PASS" if ok else "FAIL"
        print(f"Test {idx}: actual={actual}, expected={expected} -> {status}")

    print(f"Summary: {passed}/{len(test_cases)} passed")

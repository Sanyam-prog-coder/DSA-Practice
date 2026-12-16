from typing import List

####################################################################################################
##
## Problem: Longest Non-Decreasing Subarray with One Replacement
## Function: longestNonDecreasingSubarray
## Description: Given an integer array nums, find the length of the longest non-decreasing sub
##              array that can be obtained by replacing at most one element in the array.
## Parameters: nums (list[int]): A list of integers representing the array.
## Author: Ravne Sanyam Bhupendrakumar
## Date: 2026-12-16
##
####################################################################################################

class Solution:
    def longestNonDecreasingSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        # left[i]: length of longest non-decreasing subarray ending at i
        left = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                left[i] = left[i - 1] + 1

        # right[i]: length of longest non-decreasing subarray starting at i
        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                right[i] = right[i + 1] + 1

        # Baseline without replacement, plus replacing boundary elements
        ans = max(max(left), 1 + right[1], left[n - 2] + 1)

        # Check replacing each interior element nums[i]
        for i in range(1, n - 1):
            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, left[i - 1] + 1 + right[i + 1])
            else:
                ans = max(ans, left[i - 1] + 1, 1 + right[i + 1])

        return ans


def main() -> None:
    solver = Solution()

    test_cases = [
        # (nums, expected, description)
        ([1, 2, 3, 1, 2], 4, "Example 1: bridge with replacement"),
        ([2, 2, 2, 2, 2], 5, "Example 2: already non-decreasing"),
        ([5], 1, "Single element"),
        ([5, 1], 2, "Two elements decreasing"),
        ([10, 1, 2, 3], 4, "Replace first element to match right run"),
        ([1, 2, 3, 0], 4, "Replace last element to match left run"),
        ([1, 5, 2, 3, 4], 5, "Replace interior spike to connect both halves"),
        ([5, 6, 1, 2, 3], 4, "Replace peak before drop to join right run"),
        ([-10, -5, -20, -1], 4, "Negative numbers"),
        ([1, 1, 1, 1, 100, 1, 1], 7, "Replace outlier peak inside flat run"),
    ]

    for idx, (nums, expected, desc) in enumerate(test_cases, start=1):
        actual = solver.longestNonDecreasingSubarray(nums)
        status = "PASS" if actual == expected else "FAIL"
        print(f"Test {idx:02d} [{status}] ({desc}): nums={nums} -> got {actual}, expected {expected}")
        assert actual == expected, f"Failed on {desc}: got {actual}, expected {expected}"

    print("\nAll test cases passed!")


if __name__ == "__main__":
    main()

####################################################################################################
##
## Input: The input consists of a list of integers representing the array.
## Output: The output is a single integer representing the length of the longest non-decreasing sub
##         array that can be obtained by replacing at most one element in the array.    
##
####################################################################################################
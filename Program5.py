from typing import List

#####################################################################################################
##
## Problem: Longest Arithmetic Subarray with One Replacement
## Function: longestArithmetic
## Description: Given an integer array nums, find the length of the longest arithmetic subarray
##              that can be obtained by replacing at most one element in the array.
## Parameters: nums (list[int]): A list of integers representing the array. 
## Author: Ravne Sanyam Bhupendrakumar
## Date: 2026-12-17
##
#####################################################################################################

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        left_len = [1] * n
        left_len[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left_len[i] = left_len[i - 1] + 1
            else:
                left_len[i] = 2

        right_len = [1] * n
        right_len[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 2] - nums[i + 1] == nums[i + 1] - nums[i]:
                right_len[i] = right_len[i + 1] + 1
            else:
                right_len[i] = 2

        ans = max(max(left_len), max(right_len))
        if ans == n:
            return n

        for i in range(n):
            if i > 0:
                ans = max(ans, left_len[i - 1] + 1)
            if i < n - 1:
                ans = max(ans, right_len[i + 1] + 1)

            if 0 < i < n - 1:
                span = nums[i + 1] - nums[i - 1]
                if span % 2 == 0:
                    d = span // 2
                    left_count = (
                        left_len[i - 1]
                        if (i >= 2 and nums[i - 1] - nums[i - 2] == d)
                        else 1
                    )
                    right_count = (
                        right_len[i + 1]
                        if (i + 2 < n and nums[i + 2] - nums[i + 1] == d)
                        else 1
                    )
                    ans = max(ans, left_count + 1 + right_count)

        return ans


if __name__ == "__main__":
    solver = Solution()

    test_cases = [
        # (nums, expected_output, description)
        ([9, 7, 5, 10, 1], 5, "Example 1: replace 10 with 3 -> [9, 7, 5, 3, 1]"),
        ([1, 2, 6, 7], 3, "Example 2: replace 1 with -2 -> [-2, 2, 6, 7]"),
        (
            [79734, 13414, 52866, 11223, 46264, 42963],
            4,
            "Test case #889: replace 11223 with 49565 -> [52866, 49565, 46264, 42963]",
        ),
        ([1, 3, 5, 99, 9, 11], 6, "Bridge two arithmetic runs with d = 2"),
        ([10, 8, 6, 4, 2], 5, "Already arithmetic with negative d = -2"),
        ([5, 5, 5, 5], 4, "All equal elements (d = 0)"),
        ([2, 4, 99, 8, 10, 12], 6, "Replace middle outlier 99 with 6 (d = 2)"),
        ([100, 1, 2, 3], 4, "Replace first element 100 with 0 (d = 1)"),
        ([1, 2, 3, 100], 4, "Replace last element 100 with 4 (d = 1)"),
        ([1, 5, 2, 10], 3, "Odd span between neighbors (no integer midpoint bridge)"),
    ]

    for idx, (nums, expected, desc) in enumerate(test_cases, start=1):
        actual = solver.longestArithmetic(nums)
        status = "PASS" if actual == expected else "FAIL"
        print(f"Test {idx:02d} [{status}] - {desc}: got={actual}, expected={expected}")
        assert actual == expected, f"Mismatch on Test {idx}: got {actual}, expected {expected}"

    print("\nAll assertions passed.")

#####################################################################################################
##
## Input: The input consists of a list of integers representing the array for which we want to find the length of the longest arithmetic subarray that can be obtained by replacing at most one element.
## Output: The output is a single integer representing the length of the longest arithmetic subarray that can be obtained by replacing at most one element in the array.    
## 
#####################################################################################################
##############################################################################################################
##
## Problem:     Sum of Subarray Ranges
## Function:    subArrayRanges(self, nums: list[int]) -> int
## Description: Computes the sum of (max - min) across all contiguous non-empty subarrays in O(n) time
##              using monotonic stacks to count each element's contribution as a subarray maximum and minimum.
## Parameters:  nums (list[int]) - Non-empty integer array.
## Author: Ravne Sanyam Bhupendrakumar
## Date: 2026-12-20
##
##############################################################################################################

class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def sum_extremes(is_max: bool) -> int:
            stack: list[int] = []
            total = 0

            for i in range(n + 1):
                cur = float("inf") if (i == n and is_max) else (
                    float("-inf") if i == n else nums[i]
                )
                while stack and (
                    nums[stack[-1]] <= cur if is_max else nums[stack[-1]] >= cur
                ):
                    mid = stack.pop()
                    left = mid - stack[-1] if stack else mid + 1
                    right = i - mid
                    total += nums[mid] * left * right
                stack.append(i)

            return total

        return sum_extremes(True) - sum_extremes(False)


if __name__ == "__main__":
    sol = Solution()

    test_cases = [
        ([1, 2, 3], 4),
        ([1, 3, 3], 4),
        ([4, -2, -3, 4, 1], 59),
        ([5], 0),
        ([-1_000_000_000, 1_000_000_000], 2_000_000_000),
    ]

    for nums, expected in test_cases:
        actual = sol.subArrayRanges(nums)
        assert actual == expected, f"Failed for {nums}: expected {expected}, got {actual}"
        print(f"PASS: nums={nums} -> {actual}")

##############################################################################################################
##
## Input:  nums = [4, -2, -3, 4, 1]
## Output: 59
##
##############################################################################################################

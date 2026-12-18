from typing import List

######################################################################################################
##
## Problem: Minimum Cost to Partition Array into Subarrays
## Function: minimumCost
## Description: Given two integer arrays nums and cost, and an integer k, partition the array
##              nums into subarrays such that the sum of the costs of the subarrays is minimized.
##              The cost of a subarray is defined as the sum of its elements plus k times
##              the number of subarrays. Return the minimum cost to partition the array.
## Parameters: nums (list[int]): A list of integers representing the array to be partitioned
##             cost (list[int]): A list of integers representing the cost associated with each element in nums
##             k (int): An integer representing the cost multiplier for the number of subarrays 
## Author: Ravne Sanyam Bhupendrakumar
## Date: 2026-12-18
##
######################################################################################################

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        pref_n = [0] * (n + 1)
        pref_c = [0] * (n + 1)
        for idx in range(n):
            pref_n[idx + 1] = pref_n[idx] + nums[idx]
            pref_c[idx + 1] = pref_c[idx] + cost[idx]

        INF = float("inf")
        # dp[r] = min cost to partition nums[0..r-1] using `splits` subarrays so far
        dp = [INF] * (n + 1)
        dp[0] = 0

        ans = INF
        # At most n subarrays (each of length >= 1)
        for i in range(1, n + 1):
            new_dp = [INF] * (n + 1)
            for r in range(i, n + 1):
                prefix_factor = pref_n[r] + k * i
                best = INF
                for l in range(i - 1, r):
                    if dp[l] == INF:
                        continue
                    cand = dp[l] + prefix_factor * (pref_c[r] - pref_c[l])
                    if cand < best:
                        best = cand
                new_dp[r] = best
            dp = new_dp
            if dp[n] < ans:
                ans = dp[n]

        return int(ans)


def run_tests() -> None:
    sol = Solution()

    test_cases = [
        # (name, nums, cost, k, expected)
        ("Example 1", [3, 1, 4], [4, 6, 6], 1, 110),
        (
            "Example 2",
            [4, 8, 5, 1, 14, 2, 2, 12, 1],
            [7, 2, 8, 4, 2, 2, 1, 1, 2],
            7,
            985,
        ),
        ("Single element", [5], [10], 3, (5 + 3) * 10),
        ("All in one subarray vs split", [2, 2], [1, 1], 100, (4 + 100) * 2),
    ]

    for name, nums, cost, k, expected in test_cases:
        actual = sol.minimumCost(nums, cost, k)
        status = "PASS" if actual == expected else "FAIL"
        print(f"[{status}] {name}: got={actual}, expected={expected}")
        assert actual == expected, f"{name} failed: {actual} != {expected}"


if __name__ == "__main__":
    run_tests()

######################################################################################################
##
## Input: The input consists of two integer arrays nums and cost, and an integer k.
## Output: The output is a single integer representing the minimum cost to partition the array nums into subarrays, where the cost of each subarray is defined as the sum of its elements plus k times the number of subarrays.
## Input Format: The input is provided as a list of integers for nums, a list of integers for cost, and an integer for k.
## Output Format: The output is a single integer representing the minimum cost to partition the array nums into subarrays.
## Input Example: nums = [3, 1, 4], cost = [4, 6, 6], k = 1
## Output Example: 110  
##
######################################################################################################
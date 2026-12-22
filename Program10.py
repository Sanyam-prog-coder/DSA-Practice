from collections import Counter

########################################################################################################
##
## Problem: Minimize Deletions to Reduce Distinct Characters
## Function: minDeletion(self, s: str, k: int) -> int
## Description: Given a string s and an integer k, determine the minimum number of deletions required to ensure that the string contains at most k distinct characters. The function counts the frequency of each character, sorts these frequencies, and calculates the total deletions needed by summing the frequencies of the least common characters until only k distinct characters remain.
## Parameters: s (str): The input string.
##             k (int): The maximum number of distinct characters allowed in the string.
## Returns: int: The minimum number of deletions required to achieve at most k distinct characters. 
## Author: Ravne Sanyam Bhupendrakumar
## Date: 2026-12-22
##
########################################################################################################

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = sorted(Counter(s).values())

        if len(freq) <= k:
            return 0

        # Delete the (len(freq) - k) least frequent characters
        return sum(freq[: len(freq) - k])


def main() -> None:
    solver = Solution()

    test_cases = [
        ("abc", 2, 1),          # Example 1: remove one character ('a', 'b', or 'c')
        ("aabb", 2, 0),         # Example 2: already has 2 distinct chars
        ("yyyzz", 1, 2),        # Example 3: remove 'z' (freq 2)
        ("aaaa", 1, 0),         # Single distinct char, k = 1
        ("aabbcc", 1, 4),       # Keep 1 char (freq 2), delete 4 chars
        ("abcdef", 6, 0),       # Exact match on distinct count
        ("aabbccddee", 3, 4),   # Delete two pairs (freq 2 + 2)
        ("z", 5, 0),            # k greater than distinct count
    ]

    for idx, (s, k, expected) in enumerate(test_cases, start=1):
        actual = solver.minDeletion(s, k)
        status = "PASS" if actual == expected else "FAIL"
        print(
            f"Test {idx}: [{status}] s={s!r}, k={k} -> "
            f"actual={actual}, expected={expected}"
        )


if __name__ == "__main__":
    main()

########################################################################################################
##
## Input: The program reads a string and an integer k, then computes the minimum deletions required 
##          to reduce the number of distinct characters in the string to at most k.
## Output: The program prints the results of the test cases, indicating whether each test passed or 
## failed, along with the actual and expected results.
##
########################################################################################################
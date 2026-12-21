from functools import lru_cache

########################################################################################################
##
## Problem: 2060. Check if an Original String Exists Given Two Encoded Strings
## Function: possiblyEquals(self, s1: str, s2: str) -> bool
## Description: Given two encoded strings s1 and s2, determine if there exists an original string 
##              that can be encoded to both s1 and s2. The encoding replaces any substring of digits
##              with its integer value. The function uses a recursive approach with memoization to
##              explore all possible interpretations of the digit sequences in both strings.
## Parameters: s1 (str): The first encoded string.
##             s2 (str): The second encoded string.
## Returns: bool: True if there exists an original string that can be encoded to 
##          both s1 and s2, otherwise False.
## Author: Ravne Sanyam Bhupendrakumar
## Date: 2026-12-21
##
########################################################################################################

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def read_numbers(s: str, idx: int) -> list[tuple[int, int]]:
            """Return (value, next_index) for all non-empty digit prefixes."""
            res = []
            val = 0
            i = idx
            while i < len(s) and s[i].isdigit():
                val = val * 10 + int(s[i])
                i += 1
                res.append((val, i))
            return res

        @lru_cache(maxsize=None)
        def dp(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            # If s1 is ahead, s2 must consume characters to reduce diff.
            if diff > 0:
                if j < n2:
                    if s2[j].isdigit():
                        for val, nj in read_numbers(s2, j):
                            if dp(i, nj, diff - val):
                                return True
                    elif dp(i, j + 1, diff - 1):
                        return True
                return False

            # If s2 is ahead, s1 must consume characters to increase diff.
            if diff < 0:
                if i < n1:
                    if s1[i].isdigit():
                        for val, ni in read_numbers(s1, i):
                            if dp(ni, j, diff + val):
                                return True
                    elif dp(i + 1, j, diff + 1):
                        return True
                return False

            # diff == 0: both pointers are aligned.
            if i < n1 and s1[i].isdigit():
                for val, ni in read_numbers(s1, i):
                    if dp(ni, j, val):
                        return True
                return False

            if j < n2 and s2[j].isdigit():
                for val, nj in read_numbers(s2, j):
                    if dp(i, nj, -val):
                        return True
                return False

            if i < n1 and j < n2 and s1[i] == s2[j]:
                return dp(i + 1, j + 1, 0)

            return False

        return dp(0, 0, 0)


def main() -> None:
    solver = Solution()

    test_cases = [
        # (s1, s2, expected)
        ("internationalization", "i18n", True),
        ("l123e", "44", True),
        ("a5b", "c5b", False),
        ("ab", "2", True),
        ("12", "1e1", True),
        ("12", "1a1", True),        # Allowed by prefix-based digit DP
        ("a", "a", True),
        ("a", "b", False),
        ("3", "111", True),
        ("999", "999", True),
        ("2a", "a2", True),
        ("19", "1", False),
        ("a2c", "1b1c", True),
    ]

    for idx, (s1, s2, expected) in enumerate(test_cases, start=1):
        actual = solver.possiblyEquals(s1, s2)
        assert actual == expected, (
            f"Test {idx} failed for s1={s1!r}, s2={s2!r}: "
            f"expected {expected}, got {actual}"
        )
        print(f"Test {idx} passed: ({s1!r}, {s2!r}) -> {actual}")

    print(f"All {len(test_cases)} test cases passed.")


if __name__ == "__main__":
    main()

########################################################################################################
##
## Input:  s1 = "internationalization", s2 = "i18n"
## Output: True
##
########################################################################################################
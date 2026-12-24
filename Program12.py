import math
import unittest

###################################################################################################
##
## Problem: Bulb Switcher
## Function: bulbSwitch
## Description: Given n bulbs that are initially off, toggle the state of the bulbs in a
##              specific pattern for n rounds. Determine how many bulbs are on after n rounds.
## Parameters: n (int): The number of bulbs and rounds.
## Returns: int: The number of bulbs that are on after n rounds.
## Author: Ravne Sanyam Bhupendrakumar
## Date: 2026-12-24
##
###################################################################################################

class Solution:
    def bulbSwitch(self, n: int) -> int:
        return math.isqrt(n)


def simulate_bulb_switch(n: int) -> int:
    """Brute-force reference implementation for small n."""
    bulbs = [False] * n  # False = off, True = on
    for round_num in range(1, n + 1):
        for idx in range(round_num - 1, n, round_num):
            bulbs[idx] = not bulbs[idx]
    return sum(bulbs)


class TestBulbSwitch(unittest.TestCase):
    def setUp(self) -> None:
        self.sol = Solution()

    def test_examples(self) -> None:
        self.assertEqual(self.sol.bulbSwitch(0), 0)
        self.assertEqual(self.sol.bulbSwitch(1), 1)
        self.assertEqual(self.sol.bulbSwitch(3), 1)

    def test_perfect_squares_and_neighbors(self) -> None:
        cases = [
            (2, 1),
            (3, 1),
            (4, 2),
            (8, 2),
            (9, 3),
            (15, 3),
            (16, 4),
            (24, 4),
            (25, 5),
        ]
        for n, expected in cases:
            with self.subTest(n=n):
                self.assertEqual(self.sol.bulbSwitch(n), expected)

    def test_matches_brute_force_up_to_200(self) -> None:
        for n in range(0, 201):
            with self.subTest(n=n):
                self.assertEqual(self.sol.bulbSwitch(n), simulate_bulb_switch(n))

    def test_large_constraints(self) -> None:
        self.assertEqual(self.sol.bulbSwitch(10**9), 31622)
        self.assertEqual(self.sol.bulbSwitch(31622**2 - 1), 31621)
        self.assertEqual(self.sol.bulbSwitch(31622**2), 31622)


if __name__ == "__main__":
    unittest.main()

###################################################################################################
##
## Input: n (int): The number of bulbs and rounds.
## Output: int: The number of bulbs that are on after n rounds.
##
###################################################################################################
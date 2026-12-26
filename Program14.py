from typing import List

##################################################################################################
##
## Problem: Bulbs On
## Function: bulbsOn
## Description: Given a list of bulb numbers, determine which bulbs remain on after toggling.
##              Each bulb starts in the off position. Toggling a bulb flips its state.
## Parameters: bulbs (List[int]): A list of integers representing bulb numbers to toggle.
## Returns: List[int]: A sorted list of bulb numbers that remain on after all toggles.
## Author: Ravne Sanyam Bhupendrakumar
## Date: 2026-Dec-26
##
##################################################################################################

class Solution:
    def bulbsOn(self, bulbs: List[int]) -> List[int]:
        active = set()
        for bulb in bulbs:
            if bulb in active:
                active.remove(bulb)
            else:
                active.add(bulb)
        return sorted(active)


if __name__ == "__main__":
    sol = Solution()
    print(sol.bulbsOn([10, 30, 20, 10]))  # [20, 30]
    print(sol.bulbsOn([100, 100]))        # []

##################################################################################################
##
## Input: [10, 30, 20, 10]
## Output: [20, 30]
## Input: [100, 100]
## Output: []
##
##################################################################################################
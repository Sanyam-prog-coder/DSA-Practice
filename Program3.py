from typing import List

###################################################################################################
##
## Problem: Find All Groups of Farmland
## Function: findFarmland
## Description: Given a 2D grid representing farmland, find all groups of connected farmland
##              and return their coordinates. Each group is represented by the top-left and
##              bottom-right coordinates of the rectangle that encompasses the farmland.
## Parameters: land (list[list[int]]): A 2D list representing the farmland,
##              where 1 represents farmland and 0 represents non-farmland.  
## Author: Ravne Sanyam Bhupendrakumar  
## Date: 2026-12-15
##
###################################################################################################

class Solution:
    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
        m, n = len(land), len(land[0])
        result: List[List[int]] = []

        for r in range(m):
            for c in range(n):
                if land[r][c] == 1:
                    r1, c1 = r, c

                    c2 = c1
                    while c2 + 1 < n and land[r1][c2 + 1] == 1:
                        c2 += 1

                    r2 = r1
                    while r2 + 1 < m and land[r2 + 1][c1] == 1:
                        r2 += 1

                    for row in range(r1, r2 + 1):
                        for col in range(c1, c2 + 1):
                            land[row][col] = 0

                    result.append([r1, c1, r2, c2])

        return result

###################################################################################################
##
## Function: Main
## Description: Test the findFarmland function with various test cases.
## 
###################################################################################################

if __name__ == "__main__":
    test_cases = [
        (
            [[1, 0, 0], [0, 1, 1], [0, 1, 1]],
            [[0, 0, 0, 0], [1, 1, 2, 2]],
        ),
        (
            [[1, 1], [1, 1]],
            [[0, 0, 1, 1]],
        ),
        (
            [[0]],
            [],
        ),
        # Edge cases: single row, single column, multiple separated rectangles
        (
            [[1, 0, 1, 1, 0, 1]],
            [[0, 0, 0, 0], [0, 2, 0, 3], [0, 5, 0, 5]],
        ),
        (
            [[0], [1], [1], [0], [1]],
            [[1, 0, 2, 0], [4, 0, 4, 0]],
        ),
    ]

    solver = Solution()
    for idx, (grid, expected) in enumerate(test_cases, start=1):
        # Copy grid so mutating inside findFarmland doesn't affect debugging
        actual = solver.findFarmland([row[:] for row in grid])
        status = "PASS" if actual == expected else "FAIL"
        print(f"Case {idx}: {status} | got={actual}, expected={expected}")

###################################################################################################
##
## Input: [[1, 0, 0], [0, 1, 1], [0, 1, 1]]
## Output: [[0, 0, 0, 0], [1, 1, 2, 2]]
## Input: [[1, 1], [1, 1]]
## Output: [[0, 0, 1, 1]]
## Input: [[0]]
## Output: []       
##
###################################################################################################
#########################################################################################
##
## Problem: Count Pyramids in a Grid
## Function: countPyramids
## Description: Given a 2D grid of 0s and 1s, count
##              the number of pyramids and inverse pyramids that can be formed.
##              A pyramid is defined as a structure of 1s that forms a triangle shape
##              with a height of at least 2. An inverse pyramid is the same but upside
##              down. The function counts both types of pyramids in the grid.
## Parameters: grid (list[list[int]]): A 2D list representing the grid,
##              where 1 represents fertile land and 0 represents barren land.
## Author: Ravne Sanyam Bhupendrakumar
## Date: 2026-12-13
##
#########################################################################################

class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        left = [[0] * n for _ in range(m)]
        right = [[0] * n for _ in range(m)]

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    left[i][j] = (left[i][j - 1] if j > 0 else 0) + 1
            for j in range(n - 1, -1, -1):
                if grid[i][j] == 1:
                    right[i][j] = (right[i][j + 1] if j + 1 < n else 0) + 1

        total = 0
        inf = m + 1

        for c in range(n):
            # 1. Pyramids (apex at top row r, extending downwards)
            limit_down = [inf] * m
            for i in range(m):
                if grid[i][c] == 1:
                    spread = min(left[i][c], right[i][c]) - 1
                    limit_down[i] = i - spread

            end_down = -1
            for r in range(m):
                if end_down < r - 1:
                    end_down = r - 1
                while end_down + 1 < m and limit_down[end_down + 1] <= r:
                    end_down += 1
                max_h = end_down - r + 1
                if max_h >= 2:
                    total += max_h - 1

            # 2. Inverse pyramids (apex at bottom row r, extending upwards)
            limit_up = [-1] * m
            for i in range(m):
                if grid[i][c] == 1:
                    spread = min(left[i][c], right[i][c]) - 1
                    limit_up[i] = i + spread

            end_up = m
            for r in range(m - 1, -1, -1):
                if end_up > r + 1:
                    end_up = r + 1
                while end_up - 1 >= 0 and limit_up[end_up - 1] >= r:
                    end_up -= 1
                max_h = r - end_up + 1
                if max_h >= 2:
                    total += max_h - 1

        return total

if __name__ == "__main__":
    solver = Solution()

    test_cases = [
        # Example 1: 2 pyramids, 0 inverse pyramids -> 2
        ([[0, 1, 1, 0], [1, 1, 1, 1]], 2),
        # Example 2: 1 pyramid, 1 inverse pyramid -> 2
        ([[1, 1, 1], [1, 1, 1]], 2),
        # Example 3: 7 pyramids, 6 inverse pyramids -> 13
        (
            [
                [1, 1, 1, 1, 0],
                [1, 1, 1, 1, 1],
                [1, 1, 1, 1, 1],
                [0, 1, 0, 0, 1],
            ],
            13,
        ),
        # Edge case: all barren -> 0
        ([[0, 0], [0, 0]], 0),
        # Edge case: single row (height >= 2 impossible) -> 0
        ([[1, 1, 1, 1, 1]], 0),
        # Edge case: single column (width >= 3 needed for height >= 2) -> 0
        ([[1], [1], [1]], 0),
        # Edge case: 3x3 all fertile -> 3 pyramids + 3 inverse pyramids = 6
        ([[1, 1, 1], [1, 1, 1], [1, 1, 1]], 6),
    ]

    for idx, (grid, expected) in enumerate(test_cases, start=1):
        actual = solver.countPyramids(grid)
        status = "PASS" if actual == expected else "FAIL"
        print(f"Case {idx}: {status} | got={actual}, expected={expected}")

#########################################################################################
##
## Input: [[0, 1, 1, 0], [1, 1, 1, 1]]
## Output: 2
## Input: [[1, 1, 1], [1, 1, 1]]
## Output: 2
## Input: [[1, 1, 1, 1, 0], [[1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [0, 1, 0, 0, 1]]
## Output: 13
## Input: [[0, 0], [0, 0]]
## Output: 0
## Input: [[1, 1, 1, 1, 1]]     
## Output: 0
## Input: [[1], [1], [1]]
## Output: 0
## Input: [[1, 1, 1], [1, 1, 1], [1, 1, 1]]
## Output: 6
##
#########################################################################################   
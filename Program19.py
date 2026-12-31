#################################################################################
##
## Problem:     Find Center of Star Graph
## Function:    findCenter
## Description: Returns the center node shared by all edges in a valid star graph.
## Parameter:   edges (List[List[int]]) - undirected edge list of length n - 1
## Return:      int - label of the center node
## Author:      Ravne Sanyam Bhupendrakumar
## Date:        31-Dec-2026
##
#################################################################################

from typing import List


class Program19:
    def findCenter(self, edges: List[List[int]]) -> int:
        if edges[0][0] == edges[1][0] or edges[0][0] == edges[1][1]:
            return edges[0][0]
        return edges[0][1]


def main() -> None:
    solver = Program19()

    test_cases = [
        [[1, 2], [2, 3], [4, 2]],
        [[1, 2], [5, 1], [1, 3], [1, 4]],
    ]

    for i, edges in enumerate(test_cases, start=1):
        center = solver.findCenter(edges)
        print(f"Example {i}: center = {center}")


if __name__ == "__main__":
    main()

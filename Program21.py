
#################################################################################################
##
## Problem: Second Highest Digit in a String
## Function: secondHighest
## Description: Given a string s consisting of lowercase English letters and digits,
##              return the second largest digit that appears in s, or -1 if it does not exist.
## Parameter: s (str) - input string
## Return: int - the second largest digit or -1 if it does not exist
## Author: Ravne Sanyam Bhupendrakumar
## Date: 02-Jan-2027
##
#################################################################################################

class Solution:
    def secondHighest(self, s: str) -> int:
        largest = second = -1

        for ch in s:
            if ch.isdigit():
                d = int(ch)
                if d > largest:
                    second = largest
                    largest = d
                elif second < d < largest:
                    second = d

        return second


def main() -> None:
    solver = Solution()
    test_cases = [
        "dfa12321afd",
        "abc1111",
        "abcd",
        "a9b9",
        "x0y5",
    ]

    for s in test_cases:
        print(f"s={s!r} -> {solver.secondHighest(s)}")


if __name__ == "__main__":
    main()

#################################################################################################
##
## Input: "dfa12321afd"
## Output: 2
## Input: "abc1111"
## Output: -1
## Input: "abcd"
## Output: -1
## Input: "a9b9"
## Output: -1
## Input: "x0y5"
## Output: 0    
##
#################################################################################################
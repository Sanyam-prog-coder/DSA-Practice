#########################################################################################
##
##  Problem: Decrypt String from Alphabet to Integer Mapping
##  Function: replaceDigits
##  Description: Replaces each digit in the input string with a character that is
##               shifted from the previous character by the value of the digit.
##  Parameters: s (str): The input string containing letters and digits.
##  Author: Ravne Sanyam Bhupendrakumar
##  Date: 2026-12-13
##
#########################################################################################

class Solution:
    def replaceDigits(self, s: str) -> str:
        chars = list(s)

        for i in range(1, len(chars), 2):
            chars[i] = chr(ord(chars[i - 1]) + int(chars[i]))

        return "".join(chars)


if __name__ == "__main__":
    sol = Solution()
    print(sol.replaceDigits("a1c1e1"))      # Expected: abcdef
    print(sol.replaceDigits("a1b2c3d4e"))   # Expected: abbdcfdhe

#########################################################################################
##
## Input: "a1c1e1"
## Output: "abcdef"
## Input: "a1b2c3d4e"
## Output: "abbdcfdhe"
##
#########################################################################################
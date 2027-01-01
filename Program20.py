
########################################################################################
##
## Problem: First Bad Version
## Function: firstBadVersion
## Description: Given n versions [1, 2, ..., n] and an API isBadVersion(version) 
##              which returns whether version is bad. Implement a function to 
##              find the first bad version
## Parameter: n (int) - total number of versions
## Return: int - the first bad version
## Author: Ravne Sanyam Bhupendrakumar
## Date: 01-Jan-2027
##
########################################################################################

def main() -> None:
    n = 5
    bad = 4

    def isBadVersion(version: int) -> bool:
        return version >= bad

    def firstBadVersion(n: int) -> int:
        left, right = 1, n
        while left < right:
            mid = left + (right - left) // 2
            if isBadVersion(mid):
                right = mid
            else:
                left = mid + 1
        return left

    print(firstBadVersion(n))  # Output: 4


if __name__ == "__main__":
    main()

from collections import Counter

# ----------------------------------------------------------------------------------------------------------
##
## Problem:     Kth Distinct String in an Array
## Function:    kth_distinct(arr: list[str], k: int) -> str
## Description: Counts string frequencies using a Counter, then returns the k-th string with count 1
##              in order of appearance (or "" if fewer than k distinct strings exist).
## Parameter:   arr: list[str] - input array of strings, k: int - 1-based index of the distinct string
## Return:      str - the k-th distinct string, or "" if not found
## Author:      Ravne Sanyam Bhupendrakumar
## Date:        30-Dec-2026
##
# ----------------------------------------------------------------------------------------------------------


def kth_distinct(arr: list[str], k: int) -> str:
    freq = Counter(arr)

    for s in arr:
        if freq[s] == 1:
            k -= 1
            if k == 0:
                return s

    return ""


def main() -> None:
    test_cases = [
        (["d", "b", "c", "b", "c", "a"], 2, "a"),
        (["aaa", "aa", "a"], 1, "aaa"),
        (["a", "b", "a"], 3, ""),
    ]

    for i, (arr, k, expected) in enumerate(test_cases, start=1):
        actual = kth_distinct(arr, k)
        print(f'Test {i}: got "{actual}", expected "{expected}"')


if __name__ == "__main__":
    main()

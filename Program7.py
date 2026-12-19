from typing import List

##############################################################################################################
##
## Problem: Check If String Is a Prefix of Array
## Function: isPrefixString
## Description: Given a string s and an array of strings words, determine if s is a prefix of the 
##              concatenation of the strings in words. Return true if s is a prefix, otherwise return false.
## Parameters: s (str): A string to check as a prefix
##             words (list[str]): A list of strings to concatenate and check against s  
## Author: Ravne Sanyam Bhupendrakumar
## Date: 2026-12-19
##
##############################################################################################################

def isPrefixString(s: str, words: List[str]) -> bool:
    curr = ""
    for word in words:
        curr += word
        if curr == s:
            return True
        if len(curr) >= len(s):
            return False
    return False


if __name__ == "__main__":
    test_cases = [
        ("iloveleetcode", ["i", "love", "leetcode", "apples"], True),
        ("iloveleetcode", ["apples", "i", "love", "leetcode"], False),
        ("ilove", ["i", "love", "leetcode"], False),              # partial/prefix of concat only
        ("a", ["a"], True),                                       # single-word exact match
        ("aaaa", ["a", "aa", "a"], True),                         # repeated substrings
        ("leetcode", ["leet", "codee"], False),                   # overshoots length
        ("abc", ["ab", "c", "d"], True),                          # stops early at k=2
        ("z", ["a", "b", "c"], False),                            # no match
    ]

    for i, (s, words, expected) in enumerate(test_cases, 1):
        actual = isPrefixString(s, words)
        status = "PASS" if actual == expected else "FAIL"
        print(f"Case {i}: {status} | s={s!r}, words={words} | expected={expected}, actual={actual}")

##############################################################################################################
##
## Input: The program takes a string s and a list of strings words as input.
## Output: The program outputs True if s is a prefix of the concatenation of words,
##         otherwise it outputs False.
## Instructions: Run the program to test the isPrefixString function with various test cases.
##
##############################################################################################################
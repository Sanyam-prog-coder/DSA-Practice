/////////////////////////////////////////////////////////////////////////////////////////////////////////////
//
// Problem Statement: Check If String Is a Prefix of Array
//                    https://leetcode.com/problems/check-if-a-string-is-a-prefix-of-array/
// Function Name: isPrefixString
// Description: Given a string s and an array of strings words, return true if s is a prefix string of words, or false otherwise.
//
// A string s is a prefix string of words if s can be made by concatenating the first k strings in words for some k (1 <= k <= words.length).
// Author: Ravne Sanyam Bhupendrakumar
// Date: 2026-Dec-19
//
//////////////////////////////////////////////////////////////////////////////////////////////////////////////

function isPrefixString(s, words) {
    let curr = "";
    for (const word of words) {
        curr += word;
        if (curr === s) return true;
        if (curr.length >= s.length) return false;
    }
    return false;
}

function main() {
    const testCases = [
        ["iloveleetcode", ["i", "love", "leetcode", "apples"], true],
        ["iloveleetcode", ["apples", "i", "love", "leetcode"], false],
        ["ilove", ["i", "love", "leetcode"], false],
        ["a", ["a"], true],
        ["aaaa", ["a", "aa", "a"], true],
        ["leetcode", ["leet", "codee"], false],
        ["abc", ["ab", "c", "d"], true],
        ["z", ["a", "b", "c"], false],
    ];

    testCases.forEach(([s, words, expected], idx) => {
        const actual = isPrefixString(s, words);
        const status = actual === expected ? "PASS" : "FAIL";
        console.log(`Case ${idx + 1}: ${status} | expected=${expected}, actual=${actual}`);
    });
}

main();

//////////////////////////////////////////////////////////////////////////////////////////////////////////////
//
// Input: s = "iloveleetcode", words = ["i", "love", "leetcode", "apples"]
// Output: true
//
//////////////////////////////////////////////////////////////////////////////////////////////////////////////
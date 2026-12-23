#include <array>
#include <cassert>
#include <iostream>
#include <string>
#include <utility>
#include <vector>

///////////////////////////////////////////////////////////////////////////////////////////////////////
//
// Problem: Calculate the Total Appeal of a String
// Function: appealSum(const std::string& s)
// Parameters: s (const std::string&): The input string.
// Returns: long long: The total appeal of all substrings of the input string.
// Author: Ravne Sanyam Bhupendrakumar
// Date: 2026-Dec-23
//
///////////////////////////////////////////////////////////////////////////////////////////////////////

class Solution 
{
    public:
    long long appealSum(const std::string& s) 
    {
        int n = static_cast<int>(s.size());
        std::array<int, 26> lastSeen;
        lastSeen.fill(-1);

        long long totalAppeal = 0;

        for (int i = 0; i < n; ++i) 
        {
            int idx = s[i] - 'a';
            long long leftChoices = i - lastSeen[idx];
            long long rightChoices = n - i;
            totalAppeal += leftChoices * rightChoices;
            lastSeen[idx] = i;
        }

        return totalAppeal;
    }
};

int main() 
{
    Solution sol;

    const std::vector<std::pair<std::string, long long>> tests = 
    {
        {"abbca", 28LL},
        {"code", 20LL},
        {"a", 1LL},
        {"aaaa", 10LL},
        {"abcd", 20LL}
    };

    for (std::size_t i = 0; i < tests.size(); ++i) 
    {
        const auto& [s, expected] = tests[i];
        long long actual = sol.appealSum(s);
        std::cout << "Test " << (i + 1)
                  << ": s=\"" << s << "\""
                  << " | actual=" << actual
                  << " | expected=" << expected
                  << " | " << (actual == expected ? "PASS" : "FAIL") << "\n";
        assert(actual == expected);
    }

    return 0;
}

///////////////////////////////////////////////////////////////////////////////////////////////////////
//
// Input: "abbca"
// Output: 28
// Explanation: The substrings of "abbca" are:
// "a", "ab", "abb", "abbc", "abbca", "b", "bb", "bbc", "bbca", "b", "bc", "bca", "c", "ca", "a".
// The total appeal is 1 + 2 + 3 + 4 + 5 + 1 + 2 + 3 + 4 + 1 + 2 + 3 + 1 + 2 + 1 = 28.
//  
///////////////////////////////////////////////////////////////////////////////////////////////////////
/*----------------------------------------------------------------------------------------------------------
**
** Problem:     Kth Distinct String in an Array
** Function:    kthDistinct(arr, k)
** Description: Counts string frequencies using a Map, then returns the k-th string with count 1
**              in order of appearance (or "" if fewer than k distinct strings exist).
** Parameter:   arr (string[]) - input array of strings, k (number) - 1-based index of the distinct string
** Return:      string - the k-th distinct string, or "" if not found
** Author:      Ravne Sanyam Bhupendrakumar
** Date:        30-Dec-2026
**
----------------------------------------------------------------------------------------------------------*/

function kthDistinct(arr, k) {
  const freq = new Map();

  for (const s of arr) {
    freq.set(s, (freq.get(s) ?? 0) + 1);
  }

  for (const s of arr) {
    if (freq.get(s) === 1) {
      k -= 1;
      if (k === 0) {
        return s;
      }
    }
  }

  return "";
}

function main() {
  const testCases = [
    { arr: ["d", "b", "c", "b", "c", "a"], k: 2, expected: "a" },
    { arr: ["aaa", "aa", "a"], k: 1, expected: "aaa" },
    { arr: ["a", "b", "a"], k: 3, expected: "" },
  ];

  testCases.forEach(({ arr, k, expected }, i) => {
    const actual = kthDistinct(arr, k);
    console.log(`Test ${i + 1}: got "${actual}", expected "${expected}"`);
  });
}

main();

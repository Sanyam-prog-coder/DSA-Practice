#include <stdio.h>
#include <string.h>

/*----------------------------------------------------------------------------------------------------------
**
** Problem:     Kth Distinct String in an Array
** Function:    kthDistinct(char *arr[], int arrSize, int k)
** Description: Counts string frequencies using a two-pass scan, then returns the k-th string with
**              count 1 in order of appearance (or "" if fewer than k distinct strings exist).
** Parameter:   char *arr[] - input array of strings, int arrSize - number of elements,
**              int k - 1-based index of the distinct string
** Return:      const char * - pointer to the k-th distinct string in arr, or "" if not found
** Author:      Ravne Sanyam Bhupendrakumar
** Date:        30-Dec-2026
**
----------------------------------------------------------------------------------------------------------*/

const char *kthDistinct(char *arr[], int arrSize, int k)
{
    int distinctSeen = 0;

    for (int i = 0; i < arrSize; i++)
    {
        int count = 0;

        /* Count how many times arr[i] appears in arr. */
        for (int j = 0; j < arrSize; j++)
        {
            if (strcmp(arr[i], arr[j]) == 0)
            {
                count++;
            }
        }

        if (count == 1)
        {
            distinctSeen++;
            if (distinctSeen == k)
            {
                return arr[i];
            }
        }
    }

    return "";
}

int main(void)
{
    char *test1[] = {"d", "b", "c", "b", "c", "a"};
    char *test2[] = {"aaa", "aa", "a"};
    char *test3[] = {"a", "b", "a"};

    struct
    {
        char **arr;
        int size;
        int k;
        const char *expected;
    } tests[] = {
        {test1, 6, 2, "a"},
        {test2, 3, 1, "aaa"},
        {test3, 3, 3, ""},
    };

    int numTests = (int)(sizeof(tests) / sizeof(tests[0]));

    for (int i = 0; i < numTests; i++)
    {
        const char *actual = kthDistinct(tests[i].arr, tests[i].size, tests[i].k);
        printf("Test %d: got \"%s\", expected \"%s\"\n", i + 1, actual, tests[i].expected);
    }

    return 0;
}

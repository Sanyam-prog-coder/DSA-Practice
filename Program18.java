import java.util.HashMap;
import java.util.Map;

/*----------------------------------------------------------------------------------------------------------
**
** Problem:     Kth Distinct String in an Array
** Function:    kthDistinct(String[] arr, int k)
** Description: Counts string frequencies using a HashMap, then returns the k-th string with count 1
**              in order of appearance (or "" if fewer than k distinct strings exist).
** Parameter:   String[] arr - input array of strings, int k - 1-based index of the distinct string
** Return:      String - the k-th distinct string, or "" if not found
** Author:      Ravne Sanyam Bhupendrakumar
** Date:        30-Dec-2026
**
----------------------------------------------------------------------------------------------------------*/

class Program18
{
    public static String kthDistinct(String[] arr, int k)
    {
        Map<String, Integer> freq = new HashMap<>();

        for (String s : arr)
        {
            freq.put(s, freq.getOrDefault(s, 0) + 1);
        }

        for (String s : arr)
        {
            if (freq.get(s) == 1)
            {
                k--;
                if (k == 0)
                {
                    return s;
                }
            }
        }

        return "";
    }

    public static void main(String[] args)
    {
        String[][] testArrs =
        {
            {"d", "b", "c", "b", "c", "a"},
            {"aaa", "aa", "a"},
            {"a", "b", "a"}
        };
        int[] testKs = {2, 1, 3};
        String[] expected = {"a", "aaa", ""};

        for (int i = 0; i < testArrs.length; i++)
        {
            String actual = kthDistinct(testArrs[i], testKs[i]);
            System.out.printf("Test %d: got \"%s\", expected \"%s\"%n", i + 1, actual, expected[i]);
        }
    }
}

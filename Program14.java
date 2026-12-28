import java.util.*;

/**************************************************************************************************
** 
** Problem: Bulbs On
** Function: bulbsOn
** Description: Given an array of bulb numbers, determine which bulbs remain on after toggling.
**              Each bulb starts in the off position. Toggling a bulb flips its state.
** Parameters: bulbs (int[]): An array of integers representing bulb numbers to toggle.
** Returns: List<Integer>: A sorted list of bulb numbers that remain on after all toggles.
** Author: Ravne Sanyam Bhupendrakumar
** Date: 2026-Dec-26
** 
***************************************************************************************************/
class Program14 
{
    public List<Integer> bulbsOn(int[] bulbs) 
    {
        Set<Integer> active = new HashSet<>();
        for (int bulb : bulbs) 
        {
            if (!active.add(bulb)) 
            {
                active.remove(bulb);
            }
        }
        List<Integer> result = new ArrayList<>(active);
        Collections.sort(result);
        return result;
    }

    public static void main(String[] args) 
    {
        Program14 sol = new Program14();
        System.out.println(sol.bulbsOn(new int[]{10, 30, 20, 10})); // [20, 30]
        System.out.println(sol.bulbsOn(new int[]{100, 100}));       // []
    }
}

/**********************************************************************************************
**
** Input: An array of integers representing bulb numbers to toggle.
** Output: A sorted list of bulb numbers that remain on after all toggles.
** Input Example: [10, 30, 20, 10]
** Output Example: [20, 30]
** Input Example: [100, 100]
** Output Example: []
** 
**********************************************************************************************/
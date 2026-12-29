import java.util.Arrays;

/*------------------------------------------------------------------------------------------------------------
**
** Problem: Given a directed acyclic graph (DAG) with n nodes (0 to n-1), where each node has a score,
**          and a list of directed edges, find the maximum profit that can be obtained by processing
**          all nodes in an order that respects the dependencies defined by the edges.
**          The profit for processing a node is calculated as its score multiplied by its position in
**          the processing order (1-based index).
** Function: maxProfit(int n, int[][] edges, int[] score)
** Description: Bitmask dynamic programming over topological subsets to maximize weighted node order.
** Parameter: n - number of nodes; edges - directed prerequisite pairs [u, v]; score - per-node scores.
** Return: Maximum achievable profit across all valid topological orderings.
** Author: Ravne Sanyam Bhupendrakumar
** Date: 29-Dec-2026
**
-----------------------------------------------------------------------------------------------------------*/

public class Program17 
{
    public int maxProfit(int n, int[][] edges, int[] score) 
    {
        // prereq[v] stores a bitmask of all nodes that must come before v
        int[] prereq = new int[n];
        for (int[] edge : edges) 
        {
            int u = edge[0];
            int v = edge[1];
            prereq[v] |= (1 << u);
        }

        int fullMask = (1 << n) - 1;
        int[] dp = new int[1 << n];
        Arrays.fill(dp, -1);
        dp[0] = 0;

        for (int mask = 0; mask < fullMask; mask++) 
        {
            int currProfit = dp[mask];
            if (currProfit == -1) 
            {
                continue;
            }

            int pos = Integer.bitCount(mask) + 1;

            // Iterate only through nodes not yet processed
            int remaining = fullMask ^ mask;
            while (remaining != 0) 
            {
                int lsb = remaining & -remaining;
                int v = Integer.numberOfTrailingZeros(lsb);
                remaining ^= lsb;

                if ((mask & prereq[v]) == prereq[v]) 
                {
                    int nextMask = mask | lsb;
                    int newProfit = currProfit + score[v] * pos;
                    if (newProfit > dp[nextMask]) 
                    {
                        dp[nextMask] = newProfit;
                    }
                }
            }
        }

        return dp[fullMask];
    }

    public static void main(String[] args) {
        Program17 sol = new Program17();

        // Example 1: expected 8
        int n1 = 2;
        int[][] edges1 = {{0, 1}};
        int[] score1 = {2, 3};
        System.out.println("Example 1: " + sol.maxProfit(n1, edges1, score1));

        // Example 2: expected 25
        int n2 = 3;
        int[][] edges2 = {{0, 1}, {0, 2}};
        int[] score2 = {1, 6, 3};
        System.out.println("Example 2: " + sol.maxProfit(n2, edges2, score2));
    }
}

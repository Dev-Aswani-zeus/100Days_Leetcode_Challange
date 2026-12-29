class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        need = [0] * n
        for u, v in edges:
            need[v] = need[v] | (1 << u)
        total = 1 << n

        dp = [-1] * total
        dp[0] = 0

        count = [0] * total

        for mask in range(total):
            count[mask] = count[mask >> 1] + (mask & 1)
        for mask in range(total):

            if dp[mask] == -1:
                continue

            position = count[mask] + 1
            for i in range(n):

                bit = 1 << i
                if mask & bit:
                    continue
                if (mask & need[i]) == need[i]:

                    new_mask = mask | bit

                    profit = dp[mask] + score[i] * position

                    dp[new_mask] = max(dp[new_mask], profit)

        return dp[total - 1]

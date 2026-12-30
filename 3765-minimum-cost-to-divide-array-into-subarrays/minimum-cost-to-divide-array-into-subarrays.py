class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        prefix_nums = [0] * (n + 1)
        prefix_cost = [0] * (n + 1)

        for i in range(n):
            prefix_nums[i + 1] = prefix_nums[i] + nums[i]
            prefix_cost[i + 1] = prefix_cost[i] + cost[i]

        dp = [0] * (n + 1)
        q = [0]
        head = 0

        for i in range(1, n + 1):
            x = prefix_nums[i] + k

            while head + 1 < len(q):
                a = q[head]
                b = q[head + 1]

                if dp[a] - prefix_cost[a] * x >= dp[b] - prefix_cost[b] * x:
                    head += 1
                else:
                    break

            j = q[head]

            dp[i] = (
                prefix_nums[i] * prefix_cost[i]
                + k * prefix_cost[n]
                + dp[j]
                - prefix_cost[j] * x
            )

            while len(q) - head >= 2:
                a = q[-2]
                b = q[-1]

                if ((dp[b] - dp[a]) * (prefix_cost[i] - prefix_cost[b])
                    >= (dp[i] - dp[b]) * (prefix_cost[b] - prefix_cost[a])):
                    q.pop()
                else:
                    break

            q.append(i)

        return dp[n]
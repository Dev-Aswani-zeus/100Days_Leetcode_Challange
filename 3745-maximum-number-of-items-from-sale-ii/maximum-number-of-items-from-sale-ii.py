
class Solution:
    def maximumSaleItems(self, items: list[list[int]], budget: int) -> int:

        n = len(items)

        # Step 1: Find maximum factor and minimum price
        max_factor = 0
        min_price = float('inf')

        for factor, price in items:
            max_factor = max(max_factor, factor)
            min_price = min(min_price, price)

        # Step 2: Count frequency of each factor
        freq = [0] * (max_factor + 1)

        for factor, price in items:
            freq[factor] += 1

        # Step 3: Calculate gain for every factor
        gain = [0] * (max_factor + 1)

        for i in range(1, max_factor + 1):

            total = 0

            for j in range(i, max_factor + 1, i):
                total += freq[j]

            gain[i] = total - 1

        # Step 4: Collect useful items
        bonus = []

        for factor, price in items:

            if gain[factor] > 0 and price < 2 * min_price:
                bonus.append([price, gain[factor]])

        # Step 5: Buy cheapest bonus copies first
        bonus.sort()

        answer = 0

        for price, count in bonus:

            buy = min(count, budget // price)

            answer += buy * 2
            budget -= buy * price

        # Step 6: Spend remaining budget on cheapest items
        answer += budget // min_price

        return answer

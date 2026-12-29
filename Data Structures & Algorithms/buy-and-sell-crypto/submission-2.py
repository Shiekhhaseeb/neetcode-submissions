class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        # l = buying day
        # r = selling day
        l, r = 0, 1

        # Stores the maximum profit found so far
        maxP = 0

        # Keep checking while the selling pointer
        # is inside the prices array
        while r < len(prices):

            # Case 1: Selling price is greater
            # than buying price
            if prices[l] < prices[r]:

                # Calculate profit
                profit = prices[r] - prices[l]

                # Update maximum profit
                maxP = max(maxP, profit)

            else:
                # If today's price is lower or equal,
                # today becomes our new buying day
                l = r

            # Move selling pointer to the next day
            r += 1

        return maxP
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # so we want to see the max profit of buying and selling on 2 separate days as many times as we want. the only caveat is that if we sell on one day, we can not buy on the i+1 day. we can only buy starting on the i+2 day. 

        # the bruteforce would be to do an on^2 solution where we would just buy and sell on the next day. or the other days then continue our operations from there.

        # but lets think about it. lets say we bought on day 1. we have all the options of buying and sell on the rest of the days. same with day 2, same with day 3. so what if we created a memo of len(prices) * len)prices) where each index is the max profit we could get on that specific day


        # for each index, we have 3 choices, buy, sell, or skip. if we were to buy, then we go to the next one, and we only have 2 options, sell or skip. if we had sold on the previous step, we could only skip on the next step.

        # since we're tracking buying, selling or skipping, we have to keep track of our current exchange, and the current buy and sell days. 

        # our base cases are if we have sold, then we HAVE to skip the current day. if we exceed the prices list, then we hadn't gotten anything so 0
        memo = [[-1] * 2 for _ in range(len(prices))]
        def dfs(day, canBuy):
            if day >= len(prices):
                return 0

            if memo[day][canBuy] != -1:
                return memo[day][canBuy]

            if canBuy: # buy or skip
                bought = -prices[day] + dfs(day+1, False)
                memo[day][canBuy] = max(bought, dfs(day + 1, True))
            else: # sell or skip
                sold = prices[day] + dfs(day+2, True)
                memo[day][canBuy] = max(sold, dfs(day + 1, False))

            return memo[day][canBuy]

        return dfs(0, True)




class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}

        def dfs (cur_amount):
            # if we made it, then this is a valid path
            if cur_amount == amount:
                return 0

            # if we overhsot, then this is not a valid path, and we unchange our min
            if cur_amount > amount:
                return float('inf')

            if cur_amount in memo:
                return memo[cur_amount]

            minimum = float('inf')

            for coin in coins:
                take = 1 + dfs(cur_amount + coin)
                minimum = min(minimum, take)

            memo[cur_amount] = minimum
            return memo[cur_amount]



        result = dfs(0)

        return result if result != float("inf") else -1
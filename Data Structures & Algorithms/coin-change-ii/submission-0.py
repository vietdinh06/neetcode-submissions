class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        #so fo this problem, i can choose my choin an unlimited amount of times. i just have to count the amount of "distinct" times i can reach amount

        # so this already tells me 2 variables i have to keep track of, the coin im choosing (which is the index of coins) and the remaining i have left after chooosing nsome num ber of coins

        # since i can keep choosing the same coin, my recursion call will just be i, since my base case will be if i go over amount

        #for my memo, i need to know the index and the amount i hhave had

        memo = [[-1] * amount for _ in range(len(coins))]

        def dfs(start, remaining):
            # if used it up, valid combo
            if remaining == amount:
                return 1
            
            # if remaining exceeds, cannot be valid
            if remaining > amount or start >= len(coins):
                return 0

            if memo[start][remaining] != -1:
                return memo[start][remaining]

            count = 0
            for i in range(start, len(coins)):
                count += dfs(i, remaining + coins[i])
            memo[start][remaining] = count

            return memo[start][remaining]


        return dfs(0, 0)

            
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo = [[-1] * n for _ in range(m)]

        def dfs(pos_x, pos_y):
            if pos_x < 0 or pos_x >= m or pos_y < 0 or pos_y >= n:
                return 0

            if pos_x == m - 1 and pos_y == n - 1:
                return 1

            if memo[pos_x][pos_y] != -1:
                return memo[pos_x][pos_y]

            right = dfs(pos_x + 1, pos_y)
            down = dfs(pos_x, pos_y + 1)
            memo[pos_x][pos_y] = right + down
            return memo[pos_x][pos_y]

        return dfs(0, 0 )
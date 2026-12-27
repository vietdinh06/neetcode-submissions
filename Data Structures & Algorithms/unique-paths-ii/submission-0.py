class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        memo = [[-1] * len(obstacleGrid[0]) for _ in range(len(obstacleGrid))]

        def dfs(x, y):
            # out of bounds, not valid
            if x >= len(obstacleGrid) or y >= len(obstacleGrid[0]):
                return 0

            # hit obstacle, do not go further.
            if obstacleGrid[x][y] == 1:
                return 0

            # if in cache, return
            if memo[x][y] != -1:
                return memo[x][y]

            # if bottom right (m-1, n-1), valid path
            if x == (len(obstacleGrid) -1) and y == (len(obstacleGrid[0]) - 1):
                return 1

            right = dfs(x, y + 1)
            down = dfs(x + 1, y)
            memo[x][y] = down + right
            return memo[x][y]

        return dfs(0, 0)

            
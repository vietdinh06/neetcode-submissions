class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        # so for this all we really need to do is find a path thats increasing
        # we have 2 variables to consider, the x and y direction. this is because in order to find a path, we traverse along these coordinates
        # so we use a dp grid that can store the maximum path at each single cell. visualizing this, that means we know that (if a path exists) the hgihest numbers will start at the cells with the lowest number, and vice versa.

        memo = [[-1] * len(matrix[0]) for _ in range(len(matrix))]

        def dfs(x, y):
            # check if out of bounds. if it is, dont count that path

            if x < 0 or x >= len(matrix) or y < 0 or y >= len(matrix[0]):
                return 0

            if memo[x][y] != -1:
                return memo[x][y]

            # now we need to see if the next cell is greater. if it is, then traverse and count 1

            # initially, every path is technically 1

            memo[x][y] = 1

            direct = [
                (1, 0),
                (0, -1),
                (-1, 0),
                (0, 1)
            ]

            for dx, dy in direct:
                nx = x + dx
                ny = y + dy

                if (0 <= nx < len(matrix) and 0 <= ny < len(matrix[0]) and matrix[nx][ny] > matrix[x][y]):
                    memo[x][y] = max(memo[x][y], 1 + dfs(nx, ny))
           
            return memo[x][y]



        maxxed = 1

        for cx in range(len(matrix)):
            for cy in range(len(matrix[0])):
                maxxed = max(maxxed, dfs(cx, cy))

        return maxxed
        
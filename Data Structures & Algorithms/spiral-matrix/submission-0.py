class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        # so for this question, we basically just want to print everything in sort of a loop
        # i know that we're always printing in 4 directions: right, down, up, left.
        # but everytime we complete a loop, we stop 1 short when we go up. 

        # we can imagine that everytime we complete a loop, theres a "wall" makes us stop 1 early every single loop. since going up is the first point where we stop once, we know that we hit this wall we stop 1 short of the beginning, 

        # actually, since we stop right when we go up, we only increase the wall when we hit the bottom left edge then

        ans = []
        top, left, right, bottom = 0, 0, len(matrix[0]) - 1, len(matrix) - 1
        while top <= bottom and left <= right:
            # right

            for col in range(left, right + 1):
                ans.append(matrix[top][col])

            top += 1

            # down
            for row in range(top, bottom + 1):
                ans.append(matrix[row][right])
            
            right -= 1

            # left

          # Before moving left
            if top <= bottom:
                for col in range(right, left - 1, -1):
                    ans.append(matrix[bottom][col])
                bottom -= 1

            # Before moving up
            if left <= right:
                for row in range(bottom, top - 1, -1):
                    ans.append(matrix[row][left])
                left += 1

        return ans
                
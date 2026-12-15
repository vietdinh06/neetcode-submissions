class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if len(nums) == 1:
            return False

        if sum(nums) % 2 == 1:
            return False

        target = sum(nums) // 2
        memo = {}

        def dfs(start, amount):
            if amount == target:
                return True

            if amount > target or start == len(nums):
                return False

            if (start, amount) in memo:
                return memo[(start, amount)]

            memo[(start, amount)] = (
                dfs(start + 1, amount + nums[start])
                or dfs(start + 1, amount)
            )

            return memo[(start, amount)]

        return dfs(0, 0)
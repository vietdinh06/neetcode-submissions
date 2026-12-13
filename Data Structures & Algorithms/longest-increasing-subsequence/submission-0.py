class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # from every index, pick every number that is greater than that number. then from each number that we pick, keep picking the greater number until we hit the end or there is no more choices

        memo = {}

        # we need a start because we want to just pick the next numbers


        def dfs(start):
            # base case is if we either get to the very end:
            if start == len(nums):
                return 0

            # or if this is the max possible number we can pick, meaning the rest of the array is smaller than our current number we've chosen

            if start in memo:
                return memo[start]

            maxxed = 1

            for i in range(start, len(nums)):
                if nums[i] > nums[start]:
                    choose = 1 + dfs(i)
                    maxxed = max(maxxed, choose)

            memo[start] = maxxed
            return memo[start]

        maxxed = 1

        for i in range(len(nums)):
            maxxed = max(maxxed, dfs(i))

        return maxxed

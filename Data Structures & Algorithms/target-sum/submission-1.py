class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        
        # so we have a list. for each number, we have TWO choices, add it or subtract it to get to target
        # so this tells me we'll have 2 parameters, i for the index in nums, and our running sum to get to target

        # we don't have to pick the same number everytime, we choose a distinct one everytime
        # hardest part is probably figuring out the cache. 

        # since our target can be positive or negative (and the fact we could potentially subtract or add our current number to actually reach the target) our base case would be if our index is out of bounds or if we reached the end of nums and it turns out to actually equal the sum



        memo = [[-1] * (sum(nums) * 2 + 1) for _ in range(len(nums))]

        def dfs(i, running):
            # out of bounds, not valid expression
            if i > len(nums):
                return 0

            if i == len(nums):
                return 1 if running == target else 0

            if memo[i][running] != -1:
                return memo[i][running]

            # add it
            add = dfs(i + 1, running + nums[i])

            # subtract it
            subtract = dfs(i + 1, running - nums[i])

            memo[i][running] = add + subtract
            return memo[i][running]

        return dfs(0, 0)


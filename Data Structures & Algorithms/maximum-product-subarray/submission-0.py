class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_prod = 1
        min_prod = 1
        best_prod = nums[0]

        for num in nums:
            temp = max_prod
            max_prod = max(num, num * max_prod, num * min_prod)
            min_prod = min(num, num * temp, num * min_prod)
            best_prod = max(best_prod, max_prod)


        return best_prod
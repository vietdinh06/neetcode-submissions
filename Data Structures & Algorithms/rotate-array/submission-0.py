class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        start = 0
        swap_count = 0

        while swap_count < len(nums):
            temp = nums[start]
            curr = start

            while True:
                curr = (curr + k) % len(nums)

                nums[curr], temp = temp, nums[curr]

                swap_count += 1

                if curr == start:
                    break

            start += 1
class Solution:
    def missingNumber(self, nums: List[int]) -> int:

        complete = len(nums)

        for i in range(len(nums)):
            complete ^= i ^ nums[i]

        return complete
        # 011
        # 010
        # 001
        # missing 000


        # 00
        # 10 
        # missing 01

        # i see a pattern where if its all 1, then its a 0 and vice versa

        # 1000
        # 0111
        # 0110
        # 0101 MISSING
        # 0100
        # 0011
        # 0010
        # 0001
        # 0000

        # last bit - 3 1's -> 1
        # second bit - 4 1's -> 0
        # third bit - 3 1's -> 1
        # fourth bit - 1 1's -> 0

        # this is 0,8. lets say 5 is missing

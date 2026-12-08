class Solution:
    def getSum(self, a: int, b: int) -> int:

        # lets say we had 0100 and 0111
        # thats 4 + 7
        # 11 is 1011

        # first intution is to use or or xor to track all the bits
        # if we used or, then it would be 0111, which is not 1011

        # what about xor? then it would be 0011

        # so problem is to have some sort of carrywhen we add because we could have a sum that's the next increasing multipe oof 2

        # 01 and 01
        # should be 10

        # i see that the closest we get is if we xor it. but we also need to carry. but what if the bit turns to 0 if there were both 1's, then we know we need to mask the next part as a 1

        # so we should be going one bit at a time and using xor that way

        summed = 0
        carry = 0

        for i in range(32):
            a_bit = a & 1
            b_bit = b & 1

            sum_bit = a_bit ^ b_bit ^ carry

            carry = (a_bit & b_bit) | ((a_bit ^ b_bit) & carry)

            summed |= sum_bit << i

            a >>= 1
            b >>= 1

        if summed & (1 << 31):
            return ~(summed ^ 0xFFFFFFFF)

        return summed







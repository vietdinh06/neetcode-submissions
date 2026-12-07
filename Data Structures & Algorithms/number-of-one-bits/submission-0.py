class Solution:
    def hammingWeight(self, n: int) -> int:
        # see how many times you can divide the number by 2 while it has a remainder 
        res = 0

        while n > 0:
            if n % 2 == 1:
                res += 1

            n //= 2

        return res

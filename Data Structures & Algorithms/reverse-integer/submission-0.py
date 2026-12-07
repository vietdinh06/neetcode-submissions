class Solution:
    def reverse(self, x: int) -> int:
        MIN_INT = -2147483648
        MAX_INT = 2147483647

        negate = 0

        if x < 0:
            negate = 1
            x *= -1

        result = 0

        while x > 0:
            
            digit = x % 10

            if result > (MAX_INT - digit) // 10:
                return 0

            result *= 10
            result += digit
            x //= 10

        if negate:
            result *= -1

        return result
            
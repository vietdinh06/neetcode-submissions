class Solution:
    def isHappy(self, n: int) -> bool:
        # sum every digit with each digit squared. 
        # if we had seen a result before, it is false.
        # if it is 1, return true

        sett = set()

        cur_sum = self.squared(n)
        sett.add(cur_sum)

        while cur_sum != 1:
            cur_sum = self.squared(cur_sum)
            if cur_sum in sett:
                return False
            sett.add(cur_sum)
        return True


    def squared(self, n):
        summed = 0

        while n > 0:
            digit = n % 10
            summed += (digit*digit)
            n //= 10

        return summed
            
class Solution:
    def countBits(self, n: int) -> List[int]:
        res = []

        for num in range(n + 1):
            res_bits = 0
            while num > 0:
                if num & 1:
                    res_bits += 1

                num >>= 1

            res.append(res_bits)

        return res

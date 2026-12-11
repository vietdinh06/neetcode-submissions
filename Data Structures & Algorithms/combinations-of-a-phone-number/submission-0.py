class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        mapped = {
            2: ['a','b','c'],
            3: ['d','e','f'],
            4: ['g','h','i'],
            5: ['j','k','l'],
            6: ['m','n','o'],
            7: ['p','q','r','s'],
            8: ['t','u','v'],
            9: ['w','x','y','z']
        }

        res = []
        combination = ""

        if not digits:
            return []

        # so what im thinking is that we look at each digit. for each digit, we are going to choose a letter. then we will choose a letter for the next digits and repeat. we will recurively choose each pairing and combiitnation

        # our base case is if our letters is the same length as digits. should we use letters, or just the starting index?

        # well, probably not the starting index, since we need it to be the full length

        def bt(start):

            nonlocal combination

            if len(combination) == len(digits):
                res.append(combination)
                return

            int_dig = int(digits[start])

            for character in mapped[int_dig]:
                combination += character

                bt(start + 1)

                combination = combination[:-1]

        bt(0)

        return res

            
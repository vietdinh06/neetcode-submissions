class Solution:
    def checkValidString(self, s: str) -> bool:
        # so this loooks very similar to the valid parenthesis prolbme,
        # where just see if the left aand right brackets match the count of eachother
        # but this one has a wildcard, *. * can be either bracket or just empty string.
        # so this means something like ()* is right because * could just be empty and it would be ()
        # (*)) is right because it can be (()).
        # same with ((*) becasue it can be (())
        # we could have multiple * too so something like *** which could technically be ()

        left_stack = []
        star_stack = []

        for i, char in enumerate(s):
            if char == '(':
                left_stack.append(i)

            if char == '*':
                star_stack.append(i)

            if char == ')':
                if left_stack:
                    left_stack.pop()

                elif star_stack:
                    star_stack.pop()

                else:
                    return False

        while left_stack and star_stack:
            if left_stack[-1] < star_stack[-1]:
                left_stack.pop()
                star_stack.pop()
            else:
                return False

        if left_stack:
            return False

        return True

class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        path = []

        def helper(start):
            # since we have to go through every single character, we only return when we know we've gone thorugh everything. we can't have incomplete results like "[a] or [a, a]", we need to go through everything
            if start == len(s):
                res.append(path.copy())
                return

            for i in range(start, len(s)):
                
                characters = s[start:i+1]

                if self.isPalindrome(characters):
                    path.append(characters)
                    
                    helper(i+1)

                    path.pop()

            

        helper(0)

        return res




    def isPalindrome(self, s: str) -> bool:
        l = 0
        s = "".join(c.lower() for c in s if c.isalnum())
        r = len(s) - 1

        while (l < r):
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1

        return True
        
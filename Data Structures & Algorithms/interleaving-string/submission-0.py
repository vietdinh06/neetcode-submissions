class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        # so basically the problem is just asking if i could mix and match each character from both of the strings so it could match s3, while still keeping the same order. 

        # for the base case, we know that its true if the string we have now is the s3 string. otherwise, its not true.

        # since both strings can be different sizes, we need to account for their indices as well. 

        # because we need to keep track of both indices, the memo size should just be those sizes

        # for each index, we're making a decision. whether to include a character from string 1, or a character from string 2. it doesn't really matter about splitting it up into substrings because we just decide that along the way.
        if len(s1) + len(s2) != len(s3):
            return False

        memo = [[-1] * (len(s2) + 1) for _ in range(len(s1) + 1)]

        def dfs(s1_i, s2_i):
            
            if s1_i + s2_i == len(s3):
                return True

            if memo[s1_i][s2_i] != -1:
                return memo[s1_i][s2_i]

            s1_valid = False
            s2_valid = False

            if s1_i < len(s1) and s1[s1_i] == s3[s1_i + s2_i]:
                s1_valid = dfs(s1_i + 1, s2_i)
                
            if s2_i < len(s2) and s2[s2_i] == s3[s1_i + s2_i]:
                s2_valid = dfs(s1_i, s2_i + 1)
                
            memo[s1_i][s2_i] = s1_valid or s2_valid

            return memo[s1_i][s2_i]



        return dfs(0, 0)
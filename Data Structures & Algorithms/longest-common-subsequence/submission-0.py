class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # so im trying to find the longest subsequence in both strings. meaning, i have to find the longest sequence of characters that show up in both strings in order.


        # using 2 indices, i see if i the current characters are the same. if they are, then i increment both indices because we know that that is the common subsequence so far. if not, i increase just one of the characters and see how much common i can get with that.

        # this means i choose either to increase the first string or the second string. since we're findingthe longest common subsequence, that means i choose the max between the 2, because we're counting 1 if we actually do find a common character from both.

        # we need a memo for the sizes of both strings because we could end up with different sequences depending on which indice we move for eihter string.

        memo = [[-1] * len(text2) for i in range(len(text1))]

        def dfs(i_1, i_2):
            # if out of bounds, don't count this.
            if i_1 >= len(text1) or i_2 >= len(text2):
                return 0

            if memo[i_1][i_2] != -1:
                return memo[i_1][i_2]

            # if both are the same, increase by one and ove both dincies
            if text1[i_1] == text2[i_2]:
                memo[i_1][i_2] = 1 + dfs(i_1 + 1, i_2 + 1)

            # otherwise, find the max of increasing both
            else:
                count = max(dfs(i_1 + 1, i_2), dfs(i_1, i_2 + 1))  
                memo[i_1][i_2] = count

            return memo[i_1][i_2]

        return dfs(0, 0)
            



            
                


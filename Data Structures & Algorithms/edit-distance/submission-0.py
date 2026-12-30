class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        # so we're trying to get word 1 into word 2

        # for each character, we can try to remove, insert or replace a character at a positon word 1

        # so since we have to do something dependant on the position of word1 and the position of word2, the indices should be word 1 and word 2 indices. because, after all, we shouldn't insert, delete, or replace a character at position word 1 and word 2 if their characters are the same, or else that woul dbe redundant

        # like the last problem, we know we're successful if we made it past word 2 in that case. so the bounds can just be the length.
        # well actually, does this matter? cause we know for sure for any character in word1, we will ALWAYS make it be like word2. so thats not a good base case

        # would we always have to increase or decrease the size of the table depending if we add or remove a character? i don't think so. because we know for sure if we do any of those operations, then we have had to make that character equal to the character at word 2 already. if thats the case, we just continue on like normal, just counting 1 at the fact that we had to do an operation i the first place

        memo = [[-1] * len(word2) for _ in range(len(word1))]

        def dfs(w1_i, w2_i):
            if w1_i >= len(word1):
                return len(word2) - w2_i

            if w2_i >= len(word2):
                return len(word1) - w1_i

            # if they're both the same, just ocntinue on. no operation needed

            if memo[w1_i][w2_i] != -1:
                return memo[w1_i][w2_i]

            if word1[w1_i] == word2[w2_i]:
                memo[w1_i][w2_i] = 0 + dfs(w1_i + 1, w2_i + 1)
                return memo[w1_i][w2_i]
            # if not, do an operation
            # of course, we don't have to actually do the operation, but pretend as if we had done it

            # lets say we replaced our character, then we move on like it doesn't matter

            replace = 1 + dfs(w1_i + 1, w2_i + 1)

            # if we inserted, then we pretend we placed the right character. since this implies that we just were one character short, then we would just move the word2 indice

            insert = 1 + dfs(w1_i,  w2_i + 1)

            # if we removed, then we pretend we removed the character. since this implies we had one character too much than w2, then just move word1 indice

            remove = 1 + dfs(w1_i + 1, w2_i)

            # we're counting the minimum, so take the min of all operations
            memo[w1_i][w2_i] = min(replace, insert, remove)
            return memo[w1_i][w2_i]

        return dfs(0, 0)



            
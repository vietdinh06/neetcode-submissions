class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # here, we need to completely break up the word into substrings that are only within our valid word dictionary.
        # that means no leftovers. we can never have a leftover of characters that don't fit within our word dictionary.

        # so my first thought is that we will go character by character and we want to see if that string will amount to a word within our dictionary.

        # the thing is is that if our current sequence of characters turn out to be a dictionary word, another dictionary word could still encompass the entirety of that word but with extra letters

        # for example, in the second example we have applepenapple and dict iwth apple pen ape. but what if we what app instead of ape? when we would break up our word with app then lepenapple, which wouldn't map to anything.

        # so this means that when we get to a dict word, we need to determine if we need to branch off it or keep going. 

        # app
        # either [app] or app
        # [app] will just lead to lepenapple which isn't in a word dict
        # app could add "le" then it would be [apple] and we choose our next characters from there.

        memo = {}

        def dfs(start):
            if start == len(s):
                return True

            if start in memo:
                return memo[start]

            sequence = ""
            valid = False
            for i in range(start, len(s)):
                sequence += s[i]

                if sequence in wordDict:
                    if dfs(i + 1):
                        memo[start] = True
                        return True

            memo[start] = valid
            return memo[start]



        return dfs(0)













class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        # this is basically how many ways can you form string t from string s

        # so  this is simialr to the other usbsequences problem. we'll look at both string s and t indices. if both of their characters are the same, then we increment both indices.

        # we know we have a count if we reach the end of the t indice. this is because we could form a string t from string s without completely getting to teh end

        # but that means if our string s index goes over instead, then that can't have been a valid path

        # so how would we store the count in some sort of cache? well, if we're tracking the indices of both s and t, then we use those as our bounds

        memo = [[-1] * len(t) for _ in range(len(s))]

        def dfs(s_i, t_i):
            # if we reach the end of t, that means we've had to have form t out of s
            if t_i >= len(t):
                return 1

            # if we reach the end of s instead, we failed to form t

            if s_i >= len(s):
                return 0

            if memo[s_i][t_i] != -1:
                return memo[s_i][t_i]

            count = 0
            for i in range(s_i, len(s)):
                if s[i] == t[t_i]:
                    count += dfs(i + 1, t_i + 1)

            memo[s_i][t_i] = count
            return memo[s_i][t_i]


        return dfs(0, 0)

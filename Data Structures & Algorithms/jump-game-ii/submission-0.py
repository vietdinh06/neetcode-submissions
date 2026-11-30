class Solution:
    def jump(self, nums: List[int]) -> int:
        # from what i remmeber form the last question, i've had to go backwards and see if the last one can reach the goal (i + nums[i] >= goal). if it can reach the goal, then we can move our goal backwards, and continue, because this means that it is possible to get from the start to the end.
        # now this quesiton is asking the MINIMUM number of jumps to get to the end. so ideally, minimum jumps means we are most likely always using hte highest jump at any point in time. because higher jumps means minimum total number of jumps.
        # plus, since there is always a valid answer, we don't care if we can jump or not.
        # well actually, the highest jump might reach to an index that doens't ahve that many jumps. so if our maximum jump is essentially a range, then why not check each indexes of that range? then, we will simply pick the highest number ut of that range (not including our current index).
        # actually maybe i should include the current index because we have to consider like if we want to jump from index 2 in example 1 since it is possible to jump all the way to the end.

        # but maybe we shouldn't think about reaching each index. instead, we should maximize the possible range we could do. this doesn't necessarily mean the maximum jump value, but rather, the jump value plus the posiiton we're at.
        # w ehave an l and r. l is wher ewe're at and r is the max possible range.  currently
        # for each iteration, we want to ge the max of our i + nums[i every time]

        l = 0
        r = 0
        jumps = 0

        while r < len(nums) - 1:
            max_range = 0

            for i in range(l, r + 1):
                max_range = max(max_range, i + nums[i])

            l = r + 1
            r = max_range
            jumps += 1

        return jumps

            



        


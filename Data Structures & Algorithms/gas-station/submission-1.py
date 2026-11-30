class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # so the question is asking which gas station should i start at in order to go around the entire gas station
        # going around the entire gas station means getting to the same index from before
        # we fail if the current tank we have (after adding gas at our current station) is < the cost of getting to the next station
        # in order to get around, we want to maximize the gas we could possibly having while minimizing the cost to get around/

        # for the first example, i notice that if oyu started at gas[3], you never pay for cost[2] since its right after that.
        # an o(n^2) solution would be to check every index, sum the total number of gas iteratively, subtract by cost, and see if its positive at the end. if its negative at any point, then that is not a valid gas station
        
        # what if, similar to jump game problems, i check the range of each gas station? 
        if sum(gas) < sum(cost):
            return -1

        start = 0
        total = 0
        
        for i in range(len(gas)):
            total += gas[i] - cost[i]

            if total < 0:
                start = i + 1
                total = 0
                i = start

            
        return start


        

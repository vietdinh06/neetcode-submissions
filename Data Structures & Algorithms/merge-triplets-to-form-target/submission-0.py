class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        # merging a triplet means that for each  index, we can take

        # i notice that we can only achieve the target if the numbers we're looking at is less than or equal to the target. we can never choose triplets that are greater than the target, because if we use max on it, then there is no way to bring it back donw. 

        # so because we get rid of triplets that might raise our indice to something irretrievably larger than target indice, that means every number in our collection is less than target. since we can combine as many times as we want to reach target, then we can just do that

        status = False
        a,b,c = 1, 1, 1

        for triplet in triplets:
            cur_a, cur_b, cur_c = triplet

            if cur_a > target[0] or cur_b > target[1] or cur_c > target[2]:
                continue

            a = max(a, cur_a)
            b = max(b, cur_b)
            c = max(c, cur_c)

        return a == target[0] and b == target[1] and c == target[2]

            

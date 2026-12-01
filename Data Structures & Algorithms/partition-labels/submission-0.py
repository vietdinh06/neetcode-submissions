class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        
        new_arr = []
        discovered_char = set()
        for character in s:
            if character not in discovered_char:
                new_arr.append([s.find(character), s.rfind(character)])
                discovered_char.add(character)

        sorted_interval = sorted(new_arr)

        result = [sorted_interval[0]]

        for interval in range(1, len(sorted_interval)):
            if sorted_interval[interval][0] <= result[-1][1]:
                new_interval = [result[-1][0], max(sorted_interval[interval][1], result[-1][1])]
                result.pop()
                result.append(new_interval)

            else:
                result.append(sorted_interval[interval])

        result_len = []

        for start, end in result:
            result_len.append(end - start + 1)

        return result_len
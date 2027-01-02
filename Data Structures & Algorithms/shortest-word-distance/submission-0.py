class Solution:
    def shortestDistance(self, wordsDict: List[str], word1: str, word2: str) -> int:
        mapped = {}

        for word in range(len(wordsDict)):
            if wordsDict[word] in mapped:
                mapped[wordsDict[word]].append(word)
            else:
                mapped[wordsDict[word]] = [word]

        list1 = mapped[word1]
        list2 = mapped[word2]

        i, j = 0, 0
        min_dist = float("inf")

        while i < len(list1) and j < len(list2):
            min_dist = min(min_dist, abs(list1[i] - list2[j]))

            if list1[i] < list2[j]:
                i += 1
            else:
                j += 1

        return min_dist
        


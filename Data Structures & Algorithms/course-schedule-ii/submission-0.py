class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = {}

        for i in range(numCourses):
            graph[i] = []

        for course, prereq in prerequisites:
            graph[course].append(prereq)

        visited = set()
        visiting = set()
        result = []

        def dfs(node):
            if node in visiting:
                return False

            if node in visited:
                return True

            visiting.add(node)

            for neighbor in graph[node]:
                if not dfs(neighbor):
                    return False

            visited.add(node)
            visiting.remove(node)
            result.append(node)
            return True

        for node in graph:
            if not dfs(node):
                return []

        return result

        
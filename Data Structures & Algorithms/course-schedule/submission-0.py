class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        graph = {}

        for i in range(numCourses):
            graph[i] = []

        for course, prereq in prerequisites:
            graph[course].append(prereq)


        visited = set()
        visiting = set()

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
            return True

        for node in graph:
            if not dfs(node):
                return False

        return True



    

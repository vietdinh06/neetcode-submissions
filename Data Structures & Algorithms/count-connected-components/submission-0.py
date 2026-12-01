class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        visited = set()

        graph = {}

        for i in range(n):
            graph[i] = []

        for node1, node2 in edges:
            graph[node1].append(node2)
            graph[node2].append(node1)

        components = 0

        def dfs(node):
            if node in visited:
                return

            visited.add(node)

            for neighbor in graph[node]:
                dfs(neighbor)

        for node in graph:
            if node not in visited:
                dfs(node)
                components += 1

        return components
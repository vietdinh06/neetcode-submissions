class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        graph = {}
        for i in range(n):
            graph[i] = []

        for parent, child in edges:
            graph[parent].append(child)
            graph[child].append(parent)

        visited = set()

        
        def dfs(node, parent):

            if node in visited:
                return True

            visited.add(node)

            for neighbor in graph[node]:
                if neighbor == parent:
                    continue
                if dfs(neighbor, node):
                    return True

            return False

        if dfs(0, None):
            return False

        return len(visited) == n
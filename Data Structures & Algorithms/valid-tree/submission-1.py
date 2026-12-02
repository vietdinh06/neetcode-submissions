class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # i know that an undirected graph is basically a directed graph except EVERY node can go forwards or backwards.
        # a tree is just a connected acyclic graph.
        # since this is an undirected graph, we don't necessarily need to keep a separate hashset just for the vising nodes, because technically ANY node could be visited over and over again on an undirected graph.
        # so this means we can keep a simple visited set to tell us if we visited that graph before. this wouldn't work with directed because multiple paths leading to one node doesn't necessarily make it a cycle (since we have ot consider direction) but since any node can go backwards or forwards in an undirectded graph, any node being visited will always make it a cycle
        # but since we know that a node can be visited backwards or forwards, we don't want to look back at the node we were ust at (or in other words, we don't want to looka t our parent everytime we look for our neighbors fo reach node)
        # because this is undirected, we don't necessarily care about which node to where we'd start off with. if we detect a cycle, then the cycle occurs for every node

        visited = set()

        graph = {}

        for i in range(n):
            graph[i] = []

        for start, end in edges:
            graph[start].append(end)
            #remember an undirected graph goes back and forwards
            graph[end].append(start)

        def dfs(node, parent):
            if node in visited:
                return False

            visited.add(node)

            for neighbor in graph[node]:
                if neighbor == parent:
                    continue

                if not dfs(neighbor, node):
                    return False

            return True

        status = dfs(0, None)

        # check for connecitivty. if the length of our visited is not the same as n, then we didn't reach every node because we had unconnected compoonents
        if len(visited) != n:
            return False

        return status


        
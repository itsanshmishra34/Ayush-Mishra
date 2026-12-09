class Solution:
    def validPath(self, n, edges, source, destination):
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        stack = [source]
        visited = {source}

        while stack:
            node = stack.pop()
            if node == destination:
                return True

            for v in adj[node]:
                if v not in visited:
                    visited.add(v)
                    stack.append(v)

        return False
        
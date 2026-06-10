class Graph:
    def __init__(self):
        self.adj = {}

    def add_vertex(self, v):
        if v not in self.adj:
            self.adj[v] = []

    def add_edge(self, u, v):
        self.add_vertex(u)
        self.add_vertex(v)
        self.adj[u].append(v)

    def has_cycle(self):
        visited = set()
        visiting = set()

        def dfs(node):
            if node in visiting:
                return True
            if node in visited:
                return False

            visiting.add(node)
            for neigh in self.adj.get(node, []):
                if dfs(neigh):
                    return True

            visiting.remove(node)
            visited.add(node)
            return False

        for node in self.adj:
            if dfs(node):
                return True
        return False

    def topological_sort(self):
        indegree = {v: 0 for v in self.adj}
        for u in self.adj:
            for v in self.adj[u]:
                indegree[v] += 1

        queue = [v for v in indegree if indegree[v] == 0]
        order = []

        while queue:
            node = queue.pop(0)
            order.append(node)

            for neigh in self.adj[node]:
                indegree[neigh] -= 1
                if indegree[neigh] == 0:
                    queue.append(neigh)

        return order
class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:

        if n == 1:
            return [0]
            
        adj = defaultdict(list)

        for n1,n2 in edges:
            adj[n1].append(n2)
            adj[n2].append(n1)
        
        indegree = {}
        leaves = deque()

        for node, neighbour in adj.items():
            if len(neighbour)==1:
                leaves.append(node)
            indegree[node] = len(neighbour)
        
        while leaves:
            if n <= 2:
                return list(leaves)

            for i in range(len(leaves)):
                node = leaves.popleft()
                n -=1
                for nei in adj[node]:
                    indegree[nei] -=1
                    if indegree[nei] == 1:
                        leaves.append(nei)      
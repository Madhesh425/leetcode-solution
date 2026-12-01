import heapq

class Solution(object):
    def maxProbability(self, n, edges, succProb, start_node, end_node):
        """
        :type n: int
        :type edges: List[List[int]]
        :type succProb: List[float]
        :type start_node: int
        :type end_node: int
        :rtype: float
        """
        graph = [[] for _ in range(n)]
        for (u, v), p in zip(edges, succProb):
            graph[u].append((v, p))
            graph[v].append((u, p))

        best = [0.0] * n
        best[start_node] = 1.0
        pq = [(-1.0, start_node)]

        while pq:
            neg_prob, u = heapq.heappop(pq)
            curr_prob = -neg_prob

            if u == end_node:
                return curr_prob

            if curr_prob < best[u]:
                continue

            for v, edge_prob in graph[u]:
                new_prob = curr_prob * edge_prob
                if new_prob > best[v]:
                    best[v] = new_prob
                    heapq.heappush(pq, (-new_prob, v))

        return 0.0

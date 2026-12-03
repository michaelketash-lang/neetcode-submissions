class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # we need to return the minimum time it take for all n nodes to reciev the signal

        # we need to understand if it is possible to move the signals to all nodes
        graph = collections.defaultdict(list)
        for s,d,t in times:
            graph[s].append((d , t))
        
        minHeap = [(0 , k)]
        visit = set()
        t = 0

        while minHeap:
            t1 , n1 = heapq.heappop(minHeap)
            if n1 in visit:
                continue
            visit.add(n1)
            t = t1

            for n2 , t2 in graph[n1]:
                if n2 not in visit:
                    heapq.heappush(minHeap , (t1 + t2 , n2))
        return t if len(visit) == n else -1
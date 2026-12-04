class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        graph=defaultdict(list)
        for u,v,w in times:
            graph[u].append((v,w))
        dist=[float("inf")]*(n+1)
        dist[k]=0
        que=[(0,k)]
        while que:
            cur_time,node=heapq.heappop(que)
            if cur_time>dist[node]:
                continue
            for neighbour,time in graph[node]:
                if cur_time+time<dist[neighbour]:
                    dist[neighbour]=cur_time+time
                    heapq.heappush(que,(dist[neighbour],neighbour))
        ans=max(dist[1:])
        return ans if ans!=float("inf") else -1
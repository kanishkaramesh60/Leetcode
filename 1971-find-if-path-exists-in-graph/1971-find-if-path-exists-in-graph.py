from queue import deque
class Solution:
    def validPath(self, n: int, edges: list[list[int]], source: int, destination: int) -> bool:
        a=[[] for i in range(n)]
        for i in edges:
            a[i[0]].append(i[1])
            a[i[1]].append(i[0])
        vis=[False]*n
        q=deque()
        q.append(source)
        vis[source]=True
        b=0
        while q:
            node=q.popleft()
            for i in a[node]:
                if not vis[i]:
                    q.append(i)
                    vis[i]=True
                    b=node
        print(a)
        print(vis)
        return vis[destination]
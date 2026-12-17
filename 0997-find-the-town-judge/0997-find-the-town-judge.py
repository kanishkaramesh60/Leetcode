class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        if n<=1:
            return 1
        incoming=[0]*(n+1)
        outgoing=[0]*(n+1)
        for a,b in trust:
            outgoing[a]+=1
            incoming[b]+=1
        print(incoming)
        print(outgoing)
        for i in range(1,n+1):
            if incoming[i]==n-1 and outgoing[i]==0:
                return i
        return -1
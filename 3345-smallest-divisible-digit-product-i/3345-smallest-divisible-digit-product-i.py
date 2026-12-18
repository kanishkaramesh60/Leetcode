class Solution:
    def smallestNumber(self, n: int, t: int) -> int:
        c=1
        while True:
            s=str(n)
            for i in s:
                c*=int(i)
            print(n,c)
            if c%t==0:
                return n
            c=1
            n+=1
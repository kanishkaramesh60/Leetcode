class Solution:
    def checkDivisibility(self, n: int) -> bool:
        s=0
        m=1
        n=str(n)
        for i in n:
            s+=int(i)
            m*=int(i)
        if int(n)%(s+m)==0:
            return True
        else:
            return False
class Solution:
    def checkDivisibility(self, n: int) -> bool:
        s=0
        m=1
        for i in str(n):
            s+=int(i)
            m*=int(i)
        if n%(s+m)==0:
            return True
        else:
            return False
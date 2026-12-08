class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        s=0
        d=0
        n=str(n)
        for i in n:
            d+=int(i)
            s+=int(i)**2
        if s-d>=50:
            return True
        else:
            return False

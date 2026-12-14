class Solution:
    def findComplement(self, num: int) -> int:
        a=bin(num)[2:]
        b=""
        for i in range(len(a)):
            if int(a[i])==1:
                b+=str(0)
            else:
                b+=str(1)
        c=int(b,2)
        return c
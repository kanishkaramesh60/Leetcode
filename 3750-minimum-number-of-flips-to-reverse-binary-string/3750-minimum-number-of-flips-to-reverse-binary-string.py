class Solution:
    def minimumFlips(self, n: int) -> int:
        a=bin(n)[2:]
        r=a[::-1]
        if a==r:
            return 0
        c=0
        for i in range(len(a)):
            if a[i]!=r[i]:
                c+=1
        return c

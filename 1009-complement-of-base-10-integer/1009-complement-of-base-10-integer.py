class Solution:
    def bitwiseComplement(self, n: int) -> int:
        a=bin(n)[2:]
        s=""
        for i in a:
            if int(i)==0:
                s+=str(1)
            else:
                s+=str(0)
        return int(s,2)
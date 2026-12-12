class Solution:
    def validDigit(self, n: int, x: int) -> bool:
        s=str(n)
        c=0
        for i in range(len(s)):
            if int(s[i])==x:
                if i==0:
                    return False
                c+=1
        print(c)
        if c>=1:
            return True
        else:
            return False
class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        s=str(x)
        c=0
        for i in s:
            c+=int(i)
        if x%c==0:
            return c
        else:
            return -1
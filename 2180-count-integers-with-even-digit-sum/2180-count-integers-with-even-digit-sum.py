class Solution:
    def countEven(self, num: int) -> int:
        c=0
        for i in range(1,num+1):
            s=0
            i=str(i)
            for j in i:
                s+=int(j)
            if s%2==0:
                c+=1
                print(i)
        return c
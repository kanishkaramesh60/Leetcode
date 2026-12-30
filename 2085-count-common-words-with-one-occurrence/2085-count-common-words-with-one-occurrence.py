class Solution:
    def countWords(self, words1: list[str], words2: list[str]) -> int:
        a={}
        b={}
        for i in words1:
            a[i]=a.get(i,0)+1
        for i in words2:
            b[i]=b.get(i,0)+1
        a1=[]
        b1=[]
        for k,v in a.items():
            if v==1:
                a1.append(k)
        for k,v in b.items():
            if v==1:
                b1.append(k)
        c=0
        for i in a1:
            if i in b1:
                c+=1
        return c
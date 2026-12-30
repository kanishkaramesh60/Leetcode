class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> list[str]:
        c=[]
        a={}
        b={}
        s1=s1.split()
        s2=s2.split()
        for i in s1:
            a[i]=a.get(i,0)+1
        for i in s2:
            b[i]=b.get(i,0)+1
        for k,v in a.items():
            if v==1 and k not in s2:
                c.append(k)
        for k,v in b.items():
            if v==1 and k not in s1:
                c.append(k)
        return c
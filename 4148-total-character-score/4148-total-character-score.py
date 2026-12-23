class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        a={}
        b={}
        for i in word:
            a[i]=a.get(i,0)+1
        for i in range(len(chars)):
            b[chars[i]]=limits[i]
        a=dict(sorted(a.items()))
        b=dict(sorted(b.items()))
        c=0
        a1=[]
        b1=[]
        for k,v in a.items():
            if k in b:
                a1.append(v)
        for k,v in b.items():
            if k in a:
                b1.append(v)
        for i in range(len(a1)):
            c+=min(a1[i],b1[i])
        return c
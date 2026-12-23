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
        i=0
        j=0
        while i<len(a) and j<len(b):
            k1=list(a.keys())[i]
            k2=list(b.keys())[j]
            if k1==k2:
                v1=int(list(a.values())[i])
                v2=int(list(b.values())[j])
                c+=min(v1,v2)
                i+=1
                j+=1
            else:
                if ord(k1)>ord(k2):
                    j+=1
                else:
                    i+=1
            
        return c
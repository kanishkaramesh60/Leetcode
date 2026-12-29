class Solution:
    def topKFrequent(self, words: list[str], k: int) -> list[str]:
        a=[]
        d={}
        for i in words:
            d[i]=d.get(i,0)+1
        d=dict(sorted(d.items(),key=lambda x:(-x[1],x[0])))
        c=0
        for i,v in d.items():
            if c>=k:
                break
            else:
                a.append(i)
                c+=1
        return a
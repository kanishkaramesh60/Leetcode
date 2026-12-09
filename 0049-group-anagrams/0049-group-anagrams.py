class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        a=[]
        for i in strs:
            d={}
            for j in i:
                d[j]=d.get(j,0)+1
            d=dict(sorted(d.items()))
            a.append(d)
        print(a)
        b=[]
        s=[0]* len(a)
        print(s)
        for i in range(len(a)):
            if s[i]==1:
                continue
            c=[]
            c.append(strs[i])
            s[i]=1
            for j in range(i+1,len(a)):
                if a[j]==a[i]:
                    c.append(strs[j])
                    s[j]=1
            b.append(c)
            c=[]
        return b
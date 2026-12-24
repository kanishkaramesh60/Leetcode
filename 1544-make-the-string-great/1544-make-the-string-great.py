class Solution:
    def makeGood(self, s: str) -> str:
        a=""
        i=0
        while i<len(s):
            if len(a)==0:
                a+=s[i]
            else:
                b=s[i].lower()
                c=a[-1].lower()
                if b==c and s[i]!=a[-1]:
                    a=a[:-1]
                else:
                    a+=s[i]
            i+=1
        return a
        
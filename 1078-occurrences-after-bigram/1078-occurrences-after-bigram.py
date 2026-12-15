class Solution:
    def findOcurrences(self, text: str, first: str, second: str) -> list[str]:
        text=text.split()
        a=[]
        for i in range(1,len(text)-1):
            if text[i]==second and text[i-1]==first:
                a.append(text[i+1])
        return a

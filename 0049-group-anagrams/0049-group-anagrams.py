class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        d={}
        for word in strs:
            c=[0]*26
            for i in word:
                c[ord(i)-ord('a')]+=1
            b=tuple(c)
            if b not in d:
                d[b]=[]
            d[b].append(word)
        return list(d.values())
class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        word=sentence.split()
        for i in range(len(word)):
            if word[i].startswith(searchWord):
                return i+1
        return -1
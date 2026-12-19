class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        finalAns = ""
        for i in range(len(words)):
            finalAns = finalAns + words[i]
            if finalAns == s:
                return True
            if len(finalAns) > len(s):
                return False
        return False

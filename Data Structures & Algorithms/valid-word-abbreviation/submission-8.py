class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        ai = 0
        wi = 0

        while ai < len(abbr) and wi < len(word):
            if abbr[ai] == word[wi]:
                wi += 1
                ai += 1
                continue
            if abbr[ai].isdigit():
                if (int(abbr[ai]) == 0):
                    return False
                cnt = 0
                while ai < len(abbr) and abbr[ai].isdigit():
                    cnt = cnt * 10 + int(abbr[ai])
                    ai += 1
                wi += cnt
            else:
                return False

        return ai == len(abbr) and wi == len(word)

class Solution:
    def isValid(self, s: str) -> bool:
        db = {
            ')' : '(',
            ']' : '[',
            '}' : '{'
        }
        
        stkP = []

        for ch in s:
            if ch in db.keys():
                if len(stkP) == 0:
                    return False
                curr = stkP.pop()
                if curr != db[ch]:
                    return False
            else:
                stkP.append(ch)

        return len(stkP) == 0
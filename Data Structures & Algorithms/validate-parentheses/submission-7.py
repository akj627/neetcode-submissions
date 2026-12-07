class Solution:
    def isValid(self, s: str) -> bool:
        db = {
            ')' : '(',
            ']' : '[',
            '}' : '{'
        }
        
        stkP = []

        for ch in s:
            if ch == '(' or ch == '[' or ch == '{':
                stkP.append(ch);
            elif ch in db.keys():
                if len(stkP) == 0:
                    return False
                cb = db.get(ch)
                curr = stkP.pop()
                if curr != cb:
                    return False

        return len(stkP) == 0
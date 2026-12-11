class Solution:
    def simplifyPath(self, path: str) -> str:
        '''
        not needed
        path = path.replace('///', '/')
        path = path.replace('//','/')
'''
        pathSplit = path.split('/')

        stk = []
        for dir in pathSplit:
            if dir in ("","."):
                continue
            if dir == "..":
                if stk:
                    stk.pop()
            else:
                stk.append(dir)
        return "/" + "/".join(stk)
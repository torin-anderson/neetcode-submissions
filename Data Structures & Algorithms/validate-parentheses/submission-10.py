class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        complements = {')': "(", '}':'{', ']':'['}
        for i in s:
            if i in complements:
                if len(stack) == 0 or stack[-1] != complements[i]:
                    return False
                else:
                    stack.pop()
            else:
                stack.append(i)

        return len(stack) == 0
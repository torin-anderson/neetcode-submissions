class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        a, b = 0, 0
        for token in tokens:
            if token not in {'+', '-', '*', '/'}:
                stack.append(int(token))
            else:
                a,b = stack.pop(), stack.pop()
                if token == '+':
                    stack.append((a+b))
                elif token == '-':
                    stack.append((b-a))
                elif token == '*':
                    stack.append((a*b))
                elif token == '/':
                    stack.append(int(b/a))
        return stack[0]
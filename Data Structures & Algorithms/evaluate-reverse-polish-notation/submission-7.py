class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = {'+', '-', '*', '/'}

        size = len(tokens)
        if size == 1:
            return int(tokens[0])
        
        stack = []

        for token in tokens:
            if token not in operators:
                stack.append(int(token))
            else:
                right_val = stack.pop()
                left_val = stack.pop()

                if token == '+':
                    stack.append(left_val + right_val)
                elif token == '-':
                    stack.append(left_val - right_val)
                elif token == '*':
                    stack.append(left_val * right_val)
                elif token == '/':
                    stack.append(int(left_val / right_val))
        
        return stack.pop()



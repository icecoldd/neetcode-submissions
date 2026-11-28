class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = ['+', '-', '*', '/']
        operators_set = set(operators)

        size = len(tokens)
        if size == 1:
            return int(tokens[0])
        
        stack = []

        for i in range(size):
            if tokens[i] not in operators_set:
                stack.append(int(tokens[i]))
            else:
                right_val = stack.pop()
                left_val = stack.pop()

                if tokens[i] == '+':
                    stack.append(left_val + right_val)
                if tokens[i] == '-':
                    stack.append(left_val - right_val)
                if tokens[i] == '*':
                    stack.append(left_val * right_val)
                if tokens[i] == '/':
                    stack.append(int(left_val / right_val))
        
        return stack.pop()


